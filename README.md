# Operational Automation Hub — Python, ERP/WMS Extracts, Excel and Outlook

An operational automation hub that coordinates scheduled data extraction, D-1 reporting and email tasks for a fictional electronics retail and distribution-center operation. The project evolved from Power Automate Desktop flows into a Python-based hub. This case describes the stated scope and capabilities; the maturity or live status of each function has not been specified.

**Stack:** Python · pywin32/COM · Playwright · PyInstaller · Power Automate Desktop · ERP/WMS extracts · Excel · Outlook

## English

## Context

The hub brings related tasks for scheduled ERP and WMS extraction, email and reporting into one coordinated workflow. Its starting point was Power Automate Desktop, followed by an evolution toward Python.

## Problem

The work involves multiple steps across ERP and WMS extracts, Excel, report generation and Outlook. The project addresses the need to coordinate those steps, control execution, and manage repeat runs and exceptions. No measured baseline or business scale is provided.

## Approach

The described feature set includes execute, loop and stop controls, wait conditions, an execution queue while a loop runs, retry after error and detailed logs. Report-related tasks include automated D-1 report sending from scheduled ERP/WMS extracts through Excel and Outlook, PDF generation, daily duplicate prevention, and archiving by report identifier. The hub also describes a `Relatório|Destino|Status` summary, store and distribution-center performance snapshots with filter validation and duplicate prevention, and report-usage history downloads. This list documents the stated functionality; it does not assert that every feature is live.

## Data flow and architecture

At a high level, Excel supplies or receives task and report information; Python coordinates execution and wait conditions; scheduled ERP/WMS extracts provide the data; and Outlook supports email tasks. The workflow can generate D-1 PDFs, produce a `Relatório|Destino|Status` summary, and archive by report identifier. Unit performance snapshots and report-usage history downloads are also within the described scope. Execution controls, the in-run task queue, retry behavior and detailed logs support task management. Exact interfaces, schemas and deployment topology were not supplied.

**Illustrative flow:** Excel inputs and task requests → Python orchestration → scheduled ERP/WMS extracts → Excel/report outputs → D-1 PDF and Outlook tasks → report-identifier archive and logs.

## Technical decisions

The project evolved its orchestration from Power Automate Desktop toward Python. The stated stack includes pywin32/COM and Playwright, with PyInstaller for packaging. These choices align with automation and coordination across the named applications; the specific responsibility of each library and the packaging configuration are not documented. Credentials are held only in memory and must never be included in examples or artifacts.

## Evidence and outcome

The deliverable described is an operational automation hub scope covering execution controls, extraction and reporting workflows, duplicate prevention, archiving, queueing, retry behavior and logs. No test results, deployment proof, scale or measured outcomes were provided. **[IMPACT TO FILL WITH VERIFIED EVIDENCE]**

- Case page: [P4 automation hub](https://viniciusfreitas0.github.io/cases/p4-automation-hub/)
- Workflow diagram: [PNG](docs/workflow.png) · [Mermaid source](docs/workflow.mmd)
- Safe mock runner: [mock_runner.py](examples/mock_runner.py) · [synthetic input](samples/automation_input_synthetic.csv)

The mock runner writes a local simulated result only; it does not access ERP, WMS, Outlook, credentials, or real email. The files are illustrative and do not prove a live integration.

## Privacy, limitations and reproducibility

All example data for this case are **100% synthetic**. Do not use real names, credentials, file paths or system URLs. No external system credentials or live ERP/WMS/Outlook code are included. The description does not establish which listed functions are currently deployed or tested, and no company, supplier, date, volume, savings or performance result is claimed.

A safe local walkthrough can inspect the workflow diagram, run the mock runner against synthetic inputs, and review its simulated output. It does not automate ERP, WMS, Excel, Outlook, external endpoints, or production credentials. The example has no dependency lockfile or deployment configuration, so it is not a production-ready reproduction.

---

## Português (Brasil)

## Contexto

O hub reúne tarefas relacionadas a extrações agendadas de ERP e WMS, e-mail e relatórios em um fluxo coordenado. O ponto de partida foi o Power Automate Desktop, seguido por uma evolução para Python.

## Problema

O trabalho envolve várias etapas em extrações de ERP e WMS, Excel, geração de relatórios e Outlook. O projeto busca coordenar essas etapas, controlar a execução e gerenciar novas tentativas e exceções. Não foram fornecidos baseline medido nem escala operacional.

## Abordagem

O conjunto de funcionalidades descrito inclui controles para executar, repetir em loop e parar, condições de espera, fila de execução enquanto um loop está em andamento, nova tentativa após erro e logs detalhados. As tarefas de relatório incluem envio automatizado de relatórios D-1 a partir de extrações agendadas de ERP/WMS via Excel e Outlook, geração de PDF, prevenção de duplicados por dia e arquivamento por identificador do relatório. O escopo também descreve um resumo `Relatório|Destino|Status`, snapshots de desempenho de lojas e centros de distribuição com validação de filtros e prevenção de duplicados, além de downloads do histórico de uso de relatórios. A lista registra as funcionalidades informadas; não afirma que todas estejam ativas.

## Fluxo de dados e arquitetura

Em alto nível, o Excel fornece ou recebe informações de tarefas e relatórios; o Python coordena a execução e as condições de espera; as extrações agendadas de ERP/WMS fornecem os dados; e o Outlook dá suporte às tarefas de e-mail. O fluxo pode gerar PDFs D-1, produzir o resumo `Relatório|Destino|Status` e arquivar por identificador do relatório. Snapshots de desempenho das unidades e downloads do histórico de uso de relatórios também fazem parte do escopo descrito. Os controles de execução, a fila durante o loop, o comportamento de nova tentativa e os logs detalhados apoiam o gerenciamento das tarefas. Interfaces, esquemas e topologia de implantação não foram informados.

**Fluxo ilustrativo:** entradas e solicitações no Excel → orquestração em Python → extrações agendadas de ERP/WMS → saídas no Excel/relatórios → tarefas de PDF D-1 e Outlook → arquivo por identificador do relatório e logs.

## Decisões técnicas

A orquestração evoluiu de fluxos do Power Automate Desktop para Python. A stack informada inclui pywin32/COM e Playwright, com PyInstaller para empacotamento. Essas escolhas se alinham à automação e à coordenação entre os aplicativos citados; a responsabilidade específica de cada biblioteca e a configuração do empacotamento não foram documentadas. As credenciais ficam somente em memória e nunca devem ser incluídas em exemplos ou artefatos.

## Evidências e resultado

O entregável descrito é o escopo de uma central de automações operacionais com controles de execução, fluxos de extração e relatórios, prevenção de duplicados, arquivamento, fila, nova tentativa e logs. Não foram fornecidos resultados de testes, evidências de implantação, escala ou resultados medidos. **[IMPACTO A PREENCHER COM EVIDÊNCIAS VERIFICADAS]**

- Página do case: [Central de automações P4](https://viniciusfreitas0.github.io/cases/p4-automation-hub/)
- Diagrama do fluxo: [PNG](docs/workflow.png) · [Fonte Mermaid](docs/workflow.mmd)
- Executor mock seguro: [mock_runner.py](examples/mock_runner.py) · [entrada sintética](samples/automation_input_synthetic.csv)

O executor mock grava somente um resultado simulado local; não acessa ERP, WMS, Outlook, credenciais ou e-mails reais. Os arquivos são ilustrativos e não comprovam uma integração ativa.

## Privacidade, limitações e reprodutibilidade

Todos os dados de exemplo deste case são **100% sintéticos**. Não use nomes reais, credenciais, caminhos de arquivos ou URLs de sistemas. Não há credenciais de sistemas externos nem código ativo de ERP/WMS/Outlook incluídos. A descrição não confirma quais funcionalidades listadas estão implantadas ou testadas, e não reivindica empresa, fornecedor, data, volume, economia ou resultado de desempenho.

Um roteiro local seguro pode consultar o diagrama do fluxo, executar o mock runner com entradas sintéticas e revisar a saída simulada. Ele não automatiza ERP, WMS, Excel, Outlook, endpoints externos ou credenciais de produção. O exemplo não inclui arquivo de dependências nem configuração de implantação e não é uma reprodução pronta para produção.

---

**Portfolio / Portfólio:** [https://viniciusfreitas0.github.io/](https://viniciusfreitas0.github.io/) · [English version](https://viniciusfreitas0.github.io/?lang=en) · **LinkedIn:** [https://www.linkedin.com/in/vinicius-de-freitas-ventura-4ba64320a/](https://www.linkedin.com/in/vinicius-de-freitas-ventura-4ba64320a/)
