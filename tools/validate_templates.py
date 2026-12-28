#!/usr/bin/env python3
"""Static validator and normalized fingerprinting for n8n JSON templates."""
import argparse, hashlib, json, re, sys
from pathlib import Path

PLACEHOLDER = re.compile(r"^(?:YOUR_[A-Z0-9_]+|REPLACE_ME|CHANGE_ME|EXAMPLE(?:_[A-Z0-9_]+)?|N/?A|<[^<>]+>|\{\{.*\}\}|https?://example\.com(?:/.*)?)$", re.I)
EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
PHONE = re.compile(r"(?<!\w)(?:\+?\d{1,3}[\s().-]*)?(?:\(?\d{2,3}\)?[\s.-]*)?(?:\d[\s.-]*){8,13}\d(?!\w)")
JWT = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{6,}\b")
KEYLIKE = re.compile(r"(?i)\b(?:sk-[A-Za-z0-9_-]{12,}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})\b")
BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{8,}")
SECRET_KEY = re.compile(r"(?i)(?:api[_-]?key|apikey|token|password|passwd|secret|authorization)")
SENSITIVE_KEY_NAMES = {"credentials","webhookid"}
VOLATILE = {"id","position","credentials","webhookid","createdat","updatedat","versionid","meta","notes","disabled","issues","executionorder","retryonfail","onerror","continueonfail"}

def is_placeholder(v):
    return isinstance(v,str) and bool(PLACEHOLDER.fullmatch(v.strip()))

def walk(obj, path="$"):
    if isinstance(obj, dict):
        for k,v in obj.items():
            p=f"{path}.{k}"
            if str(k).lower() in SENSITIVE_KEY_NAMES: yield ("forbidden_key",p)
            if SECRET_KEY.search(str(k)) and isinstance(v,(str,int,float)) and not is_placeholder(str(v)):
                yield ("secret_field",p)
            yield from walk(v,p)
    elif isinstance(obj,list):
        for i,v in enumerate(obj): yield from walk(v,f"{path}[{i}]")
    elif isinstance(obj,str):
        s=obj.strip()
        if is_placeholder(s): return
        for label,rx in (("email",EMAIL),("phone",PHONE),("jwt",JWT),("key_pattern",KEYLIKE),("bearer",BEARER)):
            if rx.search(s): yield (label,path)
        if re.search(r"(?i)https?://[^/@\s:]+:[^/@\s]+@",s): yield ("url_credentials",path)
        if re.search(r"(?i)https?://(?:localhost|127(?:\.\d{1,3}){3}|10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})(?::\d+)?(?:/|$)",s): yield ("private_url",path)
        m=re.search(r"(?i)[?&](?:api[_-]?key|token|password|secret|access_token)=([^&#\s]+)",s)
        if m and not is_placeholder(m.group(1)): yield ("secret_url_parameter",path)

def sanitize(obj):
    if isinstance(obj,dict):
        return {k:sanitize(v) for k,v in obj.items() if str(k).lower() not in VOLATILE}
    if isinstance(obj,list): return [sanitize(v) for v in obj]
    return obj

def normalize_node(n):
    out={"name":n.get("name"),"type":n.get("type")}
    if "typeVersion" in n: out["typeVersion"]=n["typeVersion"]
    if "parameters" in n: out["parameters"]=sanitize(n["parameters"])
    return out

def normalized_hash(data):
    nodes=sorted((normalize_node(n) for n in data["nodes"]),key=lambda n:(str(n.get("name","")),str(n.get("type",""))))
    con={}
    for src,groups in sorted(data.get("connections",{}).items()):
        normgroups={}
        if isinstance(groups,dict):
            for kind,lanes in sorted(groups.items()):
                normgroups[kind]=[]
                if isinstance(lanes,list):
                    for lane in lanes:
                        normgroups[kind].append([{"node":x.get("node"),"type":x.get("type"),"index":x.get("index",0)} for x in sorted((x for x in lane if isinstance(x,dict)),key=lambda x:(str(x.get("node","")),str(x.get("type","")),x.get("index",0)))])
        con[src]=normgroups
    blob=json.dumps({"nodes":nodes,"connections":con},sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    return hashlib.sha256(blob).hexdigest()

def validate_data(data):
    errors=[]; counts={}
    if not isinstance(data,dict): return ["root_not_object"],{}
    if not isinstance(data.get("name"),str) or not data["name"].strip(): errors.append("name_missing")
    if data.get("active") is not False: errors.append("active_not_false")
    nodes=data.get("nodes")
    if not isinstance(nodes,list) or not nodes: errors.append("nodes_not_nonempty_list"); nodes=[]
    names=[]; ids=[]
    for i,n in enumerate(nodes):
        if not isinstance(n,dict): errors.append(f"node_{i}_not_object"); continue
        if not isinstance(n.get("name"),str) or not n["name"].strip(): errors.append(f"node_{i}_name_missing")
        else: names.append(n["name"])
        if not isinstance(n.get("type"),str) or not n["type"].strip(): errors.append(f"node_{i}_type_missing")
        if "id" in n: ids.append(str(n["id"]))
    if len(names)!=len(set(names)): errors.append("duplicate_node_names")
    if len(ids)!=len(set(ids)): errors.append("duplicate_node_ids")
    con=data.get("connections")
    if not isinstance(con,dict): errors.append("connections_not_object"); con={}
    name_set=set(names)
    for src,groups in con.items():
        if src not in name_set: errors.append("connection_source_missing")
        if not isinstance(groups,dict): errors.append("connection_group_invalid"); continue
        for lanes in groups.values():
            if not isinstance(lanes,list): errors.append("connection_lanes_invalid"); continue
            for lane in lanes:
                if not isinstance(lane,list): errors.append("connection_lane_invalid"); continue
                for dest in lane:
                    if not isinstance(dest,dict) or dest.get("node") not in name_set: errors.append("connection_destination_missing")
    for typ,loc in walk(data):
        counts[typ]=counts.get(typ,0)+1
        errors.append(f"sensitive_{typ}")
    return sorted(set(errors)),counts

def validate(path):
    try: data=json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except Exception: return None,["json_parse"],{}
    errors,counts=validate_data(data)
    return data,errors,counts

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("paths",nargs="+"); args=ap.parse_args()
    failed=False; seen={}
    for raw in args.paths:
        p=Path(raw); data,errors,counts=validate(p)
        print(f"{p.name}: {'PASS' if not errors else 'FAIL'}")
        print("  checks: JSON, name, inactive, nodes/names/IDs, connections, sensitive-data scan")
        print("  findings:",", ".join(f"{k}={v}" for k,v in sorted(counts.items())) if counts else "0")
        if errors: print("  errors:",", ".join(errors)); failed=True
        else:
            h=normalized_hash(data); rawhash=hashlib.sha256(p.read_bytes()).hexdigest()
            print("  normalized_sha256:",h); print("  file_sha256:",rawhash)
            if h in seen: print("  duplicate_of:",seen[h])
            else: seen[h]=p.name
    return 1 if failed else 0
if __name__=="__main__": sys.exit(main())
