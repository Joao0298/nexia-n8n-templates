<div align="center">

# NexIA · n8n Templates

**Automação comercial e operacional com clareza, controle e responsabilidade.**

Templates de workflows n8n sanitizados e inativos por padrão para negócios locais e operações B2B — com pontos de aprovação humana e verificações de consentimento onde o fluxo os implementa ou exige.

[![9 templates](https://img.shields.io/badge/templates-9-0066FF?style=for-the-badge)](templates/)
[![Validação estática](https://img.shields.io/badge/valida%C3%A7%C3%A3o-est%C3%A1tica-00A3FF?style=for-the-badge)](tools/validate_templates.py)
[![Inativos por padrão](https://img.shields.io/badge/workflows-inativos-0A1931?style=for-the-badge)](CATALOGO.md)
[![Licença NexIA](https://img.shields.io/badge/NexIA-MIT-C9A227?style=for-the-badge)](LICENSE)

</div>

> **NexIA** organiza automações reutilizáveis para atendimento, vendas, marketing e operações. Os arquivos são pontos de partida sanitizados para revisão e adaptação — não são uma implantação pronta, nem uma promessa de resultado.

**Navegação:** [Visão geral](#visão-geral) · [Catálogo](#catálogo-de-templates) · [Como usar](#como-usar) · [Segurança e LGPD](#segurança-privacidade-e-lgpd) · [Validar](#validação-e-testes) · [Licenças](#licenças-e-atribuições) · [Roadmap](#roadmap) · [Diagnóstico](#conversar-sobre-automação)

---

## Visão geral

Uma coleção curada de **9 workflows n8n**, com arquivos JSON sanitizados, estado `active: false` e validação estática. Os casos de uso cobrem rotinas de negócios locais e equipes B2B: agenda, CRM, follow-up, conteúdo, análise de chamadas, relatórios, captação imobiliária, reuniões e WordPress.

### Para quem é

- Pequenas e médias empresas que querem mapear processos repetitivos antes de automatizá-los.
- Agências e equipes B2B que precisam de uma base técnica revisável para integrações.
- Operadores n8n que sabem configurar credenciais, permissões, dados e monitoramento.

### Para quem não é

- Quem procura workflows prontos para ativar sem revisão, credenciais ou testes.
- Quem espera prospecção em massa, disparos sem consentimento ou publicação sem supervisão.
- Quem precisa de garantia de compatibilidade universal, conformidade jurídica automática ou resultado comercial assegurado.

## Catálogo de templates

Os nomes, quantidades de nodes e comportamentos abaixo foram conferidos nos arquivos JSON e em [CATALOGO.md](CATALOGO.md). **“Gate” distingue controles presentes no workflow de cuidados que o operador ainda precisa implementar.**

| Segmento | Template | O que faz | Gate humano / consentimento e pré-requisitos |
|---|---|---|---|
| Atendimento e agenda | [NexIA MVP — Agendamento](templates/agendamento.json) · 10 nodes | Agente de agenda com operações de consulta, criação, atualização e exclusão de eventos no Google Calendar. | Não possui aprovação humana explícita no fluxo. Revisar cada operação, calendário, fuso horário e prevenção de duplicidade. Requer Google Calendar e modelo OpenAI; acionado como subworkflow. |
| Atendimento e relacionamento | [NexIA MVP — WhatsApp e Follow-up](templates/whatsapp-follow-up.json) · 16 nodes | Orquestra acompanhamento de conversas em etapas temporizadas, com agente, memória e envio de texto via Evolution API. | Não implementa gate de opt-in/opt-out no próprio workflow. Exigir base legal/opt-in documentado, descadastro, limites e horários antes de conectar o canal. Requer Evolution API, Supabase, PostgreSQL e OpenAI. |
| Vendas e CRM | [NexIA MVP — SDR CRM](templates/sdr-crm.json) · 12 nodes | Assistente conectado a ferramentas de leitura e manutenção de contatos e oportunidades no Airtable. | Não contém aprovação humana explícita nem autorização para prospecção. Restringir a registros autorizados e revisar permissões de leitura/escrita. Requer Airtable e OpenAI. |
| Vendas e CRM | [Análise de chamadas — HubSpot](templates/analise-chamadas-vendas-hubspot.json) · 12 nodes | Recebe dados de chamada por webhook, solicita transcrição/análise, consulta e atualiza registros HubSpot e cria tarefas de follow-up; inclui logs e alerta Slack opcional. | Aviso e consentimento dos participantes, base legal e acesso restrito às gravações/transcrições são pré-requisitos. O fluxo verifica pontuação de confiança, mas não é uma aprovação humana geral. Requer Otter.ai, OpenAI, HubSpot e Google Sheets; Slack opcional. |
| Marketing e conteúdo | [Publicação de conteúdo com aprovação](templates/publicacao-conteudo-aprovacao.json) · 30 nodes | Agenda rascunhos, revisão, solicitação de ajustes e publicação; inclui geração/revisão de texto e imagem. | **Gate humano presente:** aprovação/rejeição e possibilidade de revisão via Telegram antes da publicação. Configure somente canais próprios/autorizados. Requer Telegram, Google Sheets e serviços de IA configurados no workflow. |
| Operações e relatórios | [Relatório semanal de agência](templates/relatorio-semanal-agencia.json) · 24 nodes | Consolida métricas HubSpot, Meta Ads e Google Ads, gera narrativa e PDF e envia relatório por e-mail a clientes. | Não possui aprovação humana de relatório antes do envio. Conferir métricas, contas, lista de clientes e destinatários. Requer HubSpot, Meta Ads, Google Ads, Google Sheets, PDFShift e Gmail/SMTP; Slack é usado no caminho de alerta. |
| Operações e reuniões | [Resumo de reuniões do Drive](templates/resumo-reunioes-drive.json) · 13 nodes | Detecta/obtém gravações no Google Drive, processa o arquivo para gerar resumo e registra o resultado no Google Sheets. | Não contém gate explícito de consentimento ou aprovação humana. Avisar participantes e obter consentimento quando exigido antes de gravar, transcrever ou processar com IA. Requer Google Drive, Google Sheets e node VLM Run. |
| Imobiliário | [Captura de leads com opt-in](templates/captura-leads-imobiliaria-optin.json) · 19 nodes | Recebe consulta de formulário próprio, valida e normaliza dados, classifica/rascunha resposta com IA, registra lead e prepara/envia primeira resposta por e-mail. | **Gate de consentimento presente:** a validação exige `body.consent === true` antes do caminho de resposta. Usar formulário próprio com consentimento documentado. Requer webhook, OpenAI, Google Sheets e Gmail. |
| E-commerce e conteúdo | [Tags WordPress com IA](templates/wordpress-tags-com-ia.json) · 32 nodes | Lê artigos via RSS, compara tags existentes e usa IA para sugerir/criar tags em site WordPress autorizado. | Não possui etapa explícita de aprovação humana antes das alterações de tags. Revisar mudanças e limitar a conta ao site autorizado. Requer RSS, WordPress e OpenAI; substitua o domínio de exemplo. |

> O inventário de origem, as notas de segurança e os fingerprints SHA-256 estão em [CATALOGO.md](CATALOGO.md). O número de nodes é o total de objetos `nodes` de cada export, incluindo notas/elementos auxiliares quando presentes.

## Como usar

1. **Obtenha o repositório.** Clone com Git ou baixe o ZIP pela página do GitHub.
   ```bash
   git clone https://github.com/Joao0298/nexia-n8n-templates.git
   cd nexia-n8n-templates
   ```
2. **Leia antes de importar.** Abra o JSON e confira nodes, parâmetros, conexões, chamadas externas, dados de entrada e saídas. Consulte também [CATALOGO.md](CATALOGO.md).
3. **Importe inativo.** No n8n, use **Workflows → Import from File**. Confirme que o workflow permaneça desativado (`active: false`); não habilite gatilhos ou execuções em produção durante a configuração.
4. **Configure credenciais no n8n.** Crie suas próprias credenciais no armazenamento de credenciais do n8n. Não cole tokens, senhas ou chaves diretamente no JSON.
5. **Substitua valores de exemplo.** Troque todos os `REPLACE_ME`, domínios de exemplo, IDs de recursos, planilhas, calendários, canais e destinatários por recursos que você controla ou tem autorização para acessar. Alguns fluxos dependem de serviços externos ou community nodes.
6. **Teste isoladamente.** Use dados sintéticos e contas de teste. Verifique permissões, erros, duplicidade, limites, destinatários e comportamento de cada integração.
7. **Revise e autorize.** Confira consentimento, retenção, acesso, opt-out e gates humanos. Só então um responsável identificado pode decidir ativar o workflow e acompanhar sua operação.

A coleção não fixa uma versão mínima/máxima universal do n8n. Verifique a compatibilidade dos nodes nativos, community nodes e serviços externos na sua própria instalação antes de importar/ativar.

## Segurança, privacidade e LGPD

- **Segredos:** nunca versione credenciais, tokens, chaves de API, senhas, cookies ou URLs privadas. Use o credential store do n8n e controle o acesso à instância.
- **Menor privilégio:** conceda a cada integração somente as permissões necessárias; prefira contas e ambientes de teste. Revise escopos de Google, CRM, WordPress, mensageria e plataformas de anúncios.
- **WhatsApp, e-mail e follow-up:** documente opt-in ou outra base legal aplicável, identifique a finalidade, ofereça e respeite opt-out e configure limites/horários. Não use listas compradas ou raspadas para disparos não solicitados. O workflow WhatsApp não substitui esses controles.
- **Captação imobiliária:** o fluxo incluído verifica `consent: true`; conecte-o a um formulário próprio que registre a manifestação do titular e o contexto do consentimento.
- **Chamadas e reuniões:** informe os participantes e obtenha consentimento quando necessário antes de gravação, transcrição, armazenamento ou processamento por IA. Avalie também os fornecedores envolvidos.
- **CRM e relatórios:** minimize os campos coletados, restrinja acesso por função, limite destinatários a contatos autorizados e defina prazos de retenção e descarte.
- **Conteúdo:** mantenha revisão humana antes de publicar textos/imagens gerados por IA. No workflow de publicação, use o gate do Telegram; em outros fluxos, estabeleça sua própria aprovação quando necessária.
- **Responsabilidade:** estes templates são material técnico inicial, não aconselhamento jurídico nem garantia de conformidade. O operador que adapta e implanta o fluxo continua responsável por avaliar e cumprir a LGPD e demais regras aplicáveis ao seu contexto.

## Validação e testes

Requer **Python 3.10+** e usa somente a biblioteca padrão. Execute a partir da raiz do repositório.

**Shell (Git Bash, macOS ou Linux):**

```bash
python tools/validate_templates.py templates/*.json
python -m unittest discover -s tests -v
```

**PowerShell:**

```powershell
python tools/validate_templates.py (Get-ChildItem templates\*.json | ForEach-Object FullName)
python -m unittest discover -s tests -v
```

O validador verifica JSON, nome, estado inativo, nodes, nomes/IDs, referências de conexões e padrões comuns de dados sensíveis. Para cada arquivo aprovado, imprime fingerprint normalizado e SHA-256 dos bytes originais. Os testes cobrem o validador, incluindo estado ativo, chaves proibidas, conexões inválidas, padrões sensíveis e normalização de hash.

**Validação estática não é teste de execução:** não confirma credenciais, conectividade, compatibilidade de serviços, qualidade dos dados ou segurança operacional de um workflow ativado.

## Licenças e atribuições

- A [LICENSE](LICENSE) MIT na raiz cobre o material de autoria NexIA no escopo do repositório.
- Templates derivados de terceiros permanecem sob suas **licenças originais**. A licença MIT da raiz não substitui nem relicencia esses arquivos.
- Atribuições, repositórios/commits de origem e modificações estão documentados em [sources/THIRD_PARTY_NOTICES.md](sources/THIRD_PARTY_NOTICES.md).
- As cópias das licenças originais estão em [sources/licenses/](sources/licenses/): MIT para os materiais de Ashkan Dorkian e Ludwig Gerdes; Apache-2.0 para o material de AttenSysAI.
- Consulte [CATALOGO.md](CATALOGO.md) para relacionar cada arquivo à sua origem, licença e fingerprint.

## Roadmap

Direções possíveis para a evolução do catálogo — **não são funcionalidades prometidas nem entregas já disponíveis**:

- Ampliar a cobertura de segmentos e processos, mantendo critérios de privacidade e consentimento.
- Adicionar diagramas e capturas de tela revisadas para facilitar a leitura dos fluxos.
- Documentar compatibilidade por versão do n8n, nodes nativos, community nodes e serviços externos.
- Expandir testes estáticos e casos de teste com fixtures sintéticas.
- Melhorar orientações de implantação, observabilidade, tratamento de falhas e operação responsável.

## Conversar sobre automação

Quer avaliar se um processo da sua empresa faz sentido para automação? Abra uma [issue no GitHub](https://github.com/Joao0298/nexia-n8n-templates/issues/new) com uma descrição **sem dados pessoais, credenciais ou informações confidenciais**.

O primeiro passo é um **diagnóstico de automação**: entender o processo, integrações, restrições, riscos e aderência de um possível workflow. É uma avaliação de escopo e viabilidade — não uma promessa de economia, receita, ROI ou resultado específico. A issue é o canal público disponível neste repositório; não há contato comercial privado anunciado aqui.

---

<div align="center">

**NexIA** · Automação com contexto, revisão e responsabilidade.

*Templates sanitizados para estudar, adaptar e validar antes de operar.*

</div>

## NexIA Atlas OS

- [Site publicado](https://nexia-atlas-os.bolt.host/)
- [Catálogo](https://nexia-atlas-os.bolt.host/#catalogo)
- [Estrutura e método](https://nexia-atlas-os.bolt.host/#estrutura-e-metodo)



