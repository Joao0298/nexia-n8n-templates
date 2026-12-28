# Template catalog

Only unique, statically validated templates are listed here. Hashes are SHA-256.

| Workflow | File | Purpose | Nodes | Node types (counts) | Normalized SHA-256 | File SHA-256 |
|---|---|---|---:|---|---|---|
| NexIA MVP - Agendamento | `templates/agendamento.json` | Calendar scheduling with AI agent and Google Calendar tools. | 10 | LangChain agent (1), OpenAI chat model (1), executeWorkflowTrigger (1), googleCalendarTool (5), set (2) | 6f3ccf197f7419b8013bf1cb391da3512a449f2e0589a92a7277643bad8d70f0 | 02d2a957da584f5e4018e0dd51d6fd3a0f92fa426e10e3796a2799aa45a3b1ff |
| NexIA MVP - SDR CRM | `templates/sdr-crm.json` | SDR/CRM support with Airtable tools, AI agent and memory. | 12 | LangChain agent (1), OpenAI chat model (1), memoryBufferWindow (1), airtableTool (6), executeWorkflowTrigger (1), set (2) | 5fc478dc5244424f809a49ef8e7599f6c40aa71233cd428d748f52c11c848e7a | 515f4dbe7ad864823225bf9a7db152799c9c0371dc47e4e42712161ade6167f3 |
| NexIA MVP - WhatsApp e Follow-up | `templates/whatsapp-follow-up.json` | WhatsApp follow-up orchestration with filtering, schedule and persistence. | 16 | LangChain agent (1), OpenAI chat model (1), memoryPostgresChat (1), filter (4), postgres (1), scheduleTrigger (1), splitInBatches (1), stickyNote (2), supabase (2), wait (1), evolutionApi (1) | 6134d9335ea6b94b97ac0723e2327cb00db22b73f39180b59870d439c97d2406 | 713fe91b2a8485e6c59e0074e9f445ea63bca5b035bd04a8ab73492f45903256 |

All templates passed static validation with zero findings in the scanned sensitive-data categories. Normalized fingerprints ignore node IDs, positions and volatile metadata while retaining node logic and connections.
