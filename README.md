# NexIA n8n Templates

A curated collection of inactive, sanitized n8n workflow templates for NexIA, local businesses and B2B teams. Templates are starting points for review and adaptation, not production-ready automations. No workflow in this repository is automatically executed or activated.

## Template index

| Template | Segment / purpose | Nodes |
|---|---|---:|
| `agendamento.json` | Local services; appointment scheduling and calendar operations. | 10 |
| `sdr-crm.json` | B2B; CRM qualification and sales support. | 12 |
| `whatsapp-follow-up.json` | Local businesses; WhatsApp support and follow-up orchestration. | 16 |
| `publicacao-conteudo-aprovacao.json` | Marketing; AI content drafting with Telegram human approval before publishing. | 30 |
| `analise-chamadas-vendas-hubspot.json` | B2B sales; call transcription/analysis and HubSpot follow-up tasks. | 12 |
| `relatorio-semanal-agencia.json` | Agencies; weekly client metrics and PDF reporting. | 24 |
| `captura-leads-imobiliaria-optin.json` | Real estate; first-party inquiry intake with a required `consent: true` gate. | 19 |
| `resumo-reunioes-drive.json` | Business operations; meeting summary from Google Drive recordings. | 13 |
| `wordpress-tags-com-ia.json` | E-commerce/content; AI-assisted WordPress post tagging. | 32 |

See [CATALOGO.md](CATALOGO.md) for source attribution, license, safety notes and SHA-256 fingerprints. Third-party license texts are preserved in [`sources/licenses/`](sources/licenses/); details are in [THIRD_PARTY_NOTICES.md](sources/THIRD_PARTY_NOTICES.md).

## Safe import and setup

1. Review the JSON, node parameters, connections and external service calls before importing.
2. In n8n, use **Workflows → Import from File**. New templates are expected to remain `active: false`.
3. Keep imported workflows inactive while creating credentials in n8n's credential store and replacing every `REPLACE_ME` placeholder.
4. Replace example domains and resource IDs with resources you own or are explicitly authorized to access.
5. Use synthetic data for initial testing. Review node compatibility and versions with your installed n8n release.
6. Do not activate until an owner has reviewed permissions, data flows, recipient lists, consent gates, rate limits, retention and error handling.

## Safety and consent

- **WhatsApp, email and follow-up:** message only contacts with documented opt-in or another verified lawful basis; provide and honor opt-out; apply rate limits and quiet hours. Do not use purchased/scraped lead lists or unsolicited bulk messaging.
- **Real estate intake:** the approved intake template requires the incoming webhook payload to include `consent: true`; connect it only to a first-party form that records consent.
- **Calls and meetings:** provide participant notice and obtain consent where required before recording, transcription or AI processing.
- **CRM and client reports:** restrict access to authorized records and existing clients; verify recipient addresses and source-account permissions.
- **Content and WordPress:** publish only to accounts/sites you control or are authorized to manage; review generated content and tag changes.
- **Credentials:** credential bindings, IDs, webhook identifiers, tokens and instance-specific export metadata were removed from the new templates. Configure secrets privately in n8n; never commit real credentials.

## Static validation and tests

Requires Python 3.10+; standard library only.

```bash
# Git Bash, macOS or Linux (shell expands the wildcard)
python tools/validate_templates.py templates/*.json
python -m unittest discover -s tests -v
```

PowerShell alternative:

```powershell
python tools/validate_templates.py (Get-ChildItem templates\*.json | ForEach-Object FullName)
python -m unittest discover -s tests -v
```

The validator checks JSON structure, inactive state, node names/types and IDs, connection references and common secret/personal-data patterns. It prints both a normalized workflow fingerprint and the raw file SHA-256. The normalized fingerprint ignores volatile n8n export identifiers and layout. Static checks do not prove that third-party services are configured correctly or that a workflow is safe to activate.

## Licensing

The root [LICENSE](LICENSE) applies to NexIA-authored repository material. Third-party-derived workflow files remain under their respective original licenses (MIT or Apache-2.0), with attribution and license copies preserved in `sources/`. See [THIRD_PARTY_NOTICES.md](sources/THIRD_PARTY_NOTICES.md).
