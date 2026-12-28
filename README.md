# NexIA n8n Templates

A small, community-oriented collection of sanitized n8n workflow templates. These files are examples for local review and adaptation; they are not production-ready automations.

## Templates

| Template | Purpose | Nodes |
|---|---|---:|
| `agendamento.json` | Calendar scheduling workflow using a calendar tool and an AI agent. | 10 |
| `sdr-crm.json` | SDR/CRM support workflow with Airtable tools, an AI agent, and memory. Review its qualification and data-handling logic before use. | 12 |
| `whatsapp-follow-up.json` | WhatsApp follow-up orchestration with filtering, scheduling, persistence, and messaging integration. | 16 |

## Safe import and setup

1. Review the JSON and every node in your own n8n instance before importing.
2. Import the JSON using **Workflows → Import from File**. Imported templates are expected to remain `active: false`.
3. Keep the workflow inactive while configuring your own integrations and testing with synthetic data.
4. Configure credentials inside n8n yourself. No credentials or tokens are distributed in this repository.
5. Replace generic placeholders (for example, `YOUR_API_KEY` or `REPLACE_ME`) with values managed privately in your n8n credential store. Never commit real credentials.
6. Check node versions and compatibility with your n8n installation.

## Safety notes

- **WhatsApp and follow-up:** obtain and document recipient consent, provide a clear opt-out route, honor opt-outs immediately, and apply rate limits and quiet hours. Do not send unsolicited messages.
- **Calendar:** review calendar ownership, permissions, time zones, duplicate prevention, and confirmation behavior before activation.
- **CRM:** review field mapping, access scope, retention, and lawful basis for processing personal data. Use synthetic records during tests.
- Review every external integration and all node parameters before activation. This repository does not execute, activate, or validate live integrations.

## Static validation and tests

Requires Python 3.10+; standard library only.

Run the validator:

```powershell
python tools/validate_templates.py templates/*.json
```

Run unit tests:

```powershell
python -m unittest discover -s tests -v
```

The validator checks JSON structure, inactive state, node names/types and uniqueness, connection references, and common secret/personal-data patterns. It also prints a normalized SHA-256 fingerprint for duplicate comparison. Static checks cannot prove that a workflow is safe or functionally correct.

## License

Released under the MIT License. See [LICENSE](LICENSE).
