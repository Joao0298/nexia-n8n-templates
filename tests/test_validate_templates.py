import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate_templates import validate_data, normalized_hash

def base():
    return {"name":"Fixture","active":False,"nodes":[
        {"id":"a1","name":"Start","type":"n8n-nodes-base.manualTrigger","typeVersion":1,"position":[0,0],"parameters":{"mode":"once"}},
        {"id":"b1","name":"Finish","type":"n8n-nodes-base.noOp","typeVersion":1,"position":[200,0],"parameters":{}}
    ],"connections":{"Start":{"main":[[{"node":"Finish","type":"main","index":0}]]}}}

class ValidatorTests(unittest.TestCase):
    def test_valid_template_passes(self):
        self.assertEqual(validate_data(base())[0],[])
    def test_active_true_fails(self):
        d=base(); d["active"]=True
        self.assertIn("active_not_false",validate_data(d)[0])
    def test_credentials_and_webhookid_fail(self):
        for key in ("credentials","webhookId"):
            d=base(); d["nodes"][0][key]={}
            self.assertIn("sensitive_forbidden_key",validate_data(d)[0])
    def test_missing_connection_destination_fails(self):
        d=base(); d["connections"]["Start"]["main"][0][0]["node"]="Missing"
        self.assertIn("connection_destination_missing",validate_data(d)[0])
    def test_secret_email_phone_fail(self):
        fixtures=("Bearer "+"a"*20, "person"+"@"+"example.org", "+55 "+"11 "+"98765"+"-4321", "sk-"+"1"*28)
        for value in fixtures:
            d=base(); d["nodes"][0]["parameters"]["memo"]=value
            self.assertTrue(validate_data(d)[0],msg="fixture should be rejected")
    def test_normalized_hash_ignores_ids_and_positions(self):
        a=base(); b=base()
        b["nodes"][0]["id"]="different"; b["nodes"][0]["position"]=[99,99]
        b["nodes"][1]["id"]="other"; b["nodes"][1]["position"]=[999,999]
        self.assertEqual(normalized_hash(a),normalized_hash(b))
    def test_different_templates_have_different_hashes(self):
        a=base(); b=base(); b["nodes"][1]["parameters"]={"operation":"different"}
        self.assertNotEqual(normalized_hash(a),normalized_hash(b))

if __name__=="__main__": unittest.main()
