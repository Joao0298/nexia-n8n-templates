# Third-party notices and source provenance

The following workflow JSONs are adapted from public repositories. The original permissive license text is preserved under [`licenses/`](licenses/). Source revisions below are the exact commits cloned and inspected for this curation.

## Ashkan Dorkian — MIT

- Repository: https://github.com/dorkian/n8n-workflows
- License: MIT; copyright notice in `licenses/dorkian-MIT.txt`.
- Audited source commit: `9725bb4c7f75a70836e56d124a4379ce855de3f9`.
- Derived workflows:
  - `templates/publicacao-conteudo-aprovacao.json` from `templates/ai-weekly-content-publisher/workflow.json`.
  - `templates/analise-chamadas-vendas-hubspot.json` from `templates/sales-call-analyzer/workflow-hubspot.json`.
  - `templates/relatorio-semanal-agencia.json` from `templates/white-label-weekly-reports/workflow.json`.
  - `templates/captura-leads-imobiliaria-optin.json` from `templates/real-estate-lead-intake/workflow-intake.json`.
- Modifications: removed credential bindings, node/workflow/webhook IDs, account-specific resource identifiers, private/example webhook URLs, email/phone literals and export-only metadata; set `active: false`; replaced account-specific values with `REPLACE_ME`. The real-estate intake validation was strengthened to require `body.consent === true` before the first reply path.

## AttenSysAI — Apache-2.0

- Repository: https://github.com/AttenSysAI/n8n-workflows
- License: Apache-2.0; full license preserved in `licenses/attensysai-APACHE-2.0.txt`.
- Audited source commit: `9ccf4f37f795801dfdf6f3be2d7dc9e8d0dd7866`.
- Derived workflow: `templates/resumo-reunioes-drive.json` from `workflows/auto-meeting-summarizer/workflow.json`.
- Modifications: removed credential bindings, node/workflow IDs, Google Drive/Sheets resource identifiers, pinned data and export metadata; set `active: false`; replaced resource references with placeholders.

## Ludwig Gerdes — MIT

- Repository: https://github.com/LudwigGerdes/workflow-templates
- License: MIT; copyright notice in `licenses/ludwiggerdes-MIT.txt`.
- Audited source commit: `23fc57c844225ffd6203cd2edd3b042233feb5f6`.
- Derived workflow: `templates/wordpress-tags-com-ia.json` from `auto_tag_blog_posts_in_wordpress_with_ai.json`.
- Modifications: removed credential bindings, node/workflow IDs, static/pinned data and export metadata; replaced the original site domain with `https://example.com`; removed the creator's personal profile link from the workflow note; set `active: false`.

## Scope and disclaimer

Source repositories were reviewed for explicit MIT or Apache-2.0 licensing before reuse. The source licenses govern the corresponding third-party-derived template files; the repository root MIT license does not replace or override them. All new templates are inactive and require user-provided credentials and resource configuration. No template was imported into a live n8n instance, executed, activated or used to send messages during this curation.
