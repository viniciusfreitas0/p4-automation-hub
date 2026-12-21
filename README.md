# Automation Hub — Python, SAP GUI, Excel and Outlook

A desktop automation hub that coordinates data extraction, email and reporting tasks. The project evolved from Power Automate Desktop and VBScript/SAP GUI scripting into a Python-based hub. This case describes the stated scope and capabilities; the maturity or live status of each function has not been specified.

**Stack:** Python · pywin32/COM · Playwright · PyInstaller · VBScript · Power Automate Desktop · SAP GUI · Excel · Outlook

## Context

The hub brings related desktop tasks for data extraction, email and reporting into one coordinated workflow. Its starting point was Power Automate Desktop combined with VBScript and SAP GUI scripting, followed by an evolution toward Python.

## Problem

The work involves multiple steps across SAP GUI, Excel, report generation and Outlook. The project addresses the need to coordinate those steps, control execution, and manage repeat runs and exceptions. No measured baseline or business scale is provided.

## Approach

The described feature set includes execute, loop and stop controls, wait conditions, a task queue while a loop runs, error restart and detailed logs. Order-related tasks include D-1 and partial sending from Excel through SAP and Outlook, PDF generation, daily duplicate prevention, and archiving by order number. The hub also describes a `Pedido|E-mail|Status` report, regional branch-performance snapshots with filter validation and duplicate prevention, and report-usage history downloads. This list documents the stated functionality; it does not assert that every feature is live.

## Data flow and architecture

At a high level, Excel supplies or receives task and order information; Python coordinates execution and wait conditions; SAP GUI is used for SAP-related steps; and Outlook supports email tasks. The workflow can generate PDFs, produce a `Pedido|E-mail|Status` report, and archive by order number. Regional snapshots and report-usage history downloads are also within the described scope. Execution controls, the in-run task queue, restart behavior and detailed logs support task management. Exact interfaces, schemas and deployment topology were not supplied.

**Illustrative flow:** Excel inputs and task requests → Python orchestration → SAP GUI interactions → Excel/report outputs → PDF and Outlook tasks → order-number archive and logs.

## Technical decisions

The project evolved its orchestration from Power Automate Desktop and VBScript/SAP GUI scripting toward Python. The stated stack includes pywin32/COM and Playwright, with PyInstaller for packaging. These choices align with desktop automation and coordination across the named applications; the specific responsibility of each library and the packaging configuration are not documented. Credentials are held only in memory and must never be included in examples or artifacts.

## Evidence and outcome

The deliverable described is a desktop automation hub scope covering execution controls, order and reporting workflows, duplicate prevention, archiving, queueing, restart behavior and logs. No test results, deployment proof, scale or measured outcomes were provided. **[IMPACT TO FILL WITH VERIFIED EVIDENCE]**

- Case page: [P4 automation hub](https://viniciusfreitas0.github.io/cases/p4-automation-hub/)
- Workflow diagram: [PNG](docs/workflow.png) · [Mermaid source](docs/workflow.mmd)
- Safe mock runner: [mock_runner.py](examples/mock_runner.py) · [synthetic input](samples/automation_input_synthetic.csv)

The mock runner writes a local simulated result only; it does not access SAP, Outlook, credentials, or real email. The files are illustrative and do not prove a live integration.

## Privacy, limitations and reproducibility

All example data for this case are **100% synthetic**. Do not use real names, credentials, file paths or system URLs. No external system credentials or live SAP/Outlook code are included. The description does not establish which listed functions are currently deployed or tested, and no company, supplier, date, volume, savings or performance result is claimed.

A safe local walkthrough can inspect the workflow diagram, run the mock runner against synthetic inputs, and review its simulated output. It does not automate SAP GUI, Excel, Outlook, external endpoints, or production credentials. The example has no dependency lockfile or deployment configuration, so it is not a production-ready reproduction.

---

# Automation Hub — Python, SAP GUI, Excel e Outlook

Um hub de automação desktop que coordena tarefas de extração de dados, e-mail e relatórios. O projeto evoluiu de Power Automate Desktop e VBScript/script do SAP GUI para um hub em Python. Este case descreve o escopo e as funcionalidades informadas; não foi especificado o estágio ou status ativo de cada função.

**Stack:** Python · pywin32/COM · Playwright · PyInstaller · VBScript · Power Automate Desktop · SAP GUI · Excel · Outlook

## Contexto

O hub reúne tarefas desktop relacionadas a extração de dados, e-mail e relatórios em um fluxo coordenado. O ponto de partida foi Power Automate Desktop combinado com VBScript e script do SAP GUI, seguido por uma evolução para Python.

## Problema

O trabalho envolve várias etapas no SAP GUI, Excel, geração de relatórios e Outlook. O projeto busca coordenar essas etapas, controlar a execução e gerenciar novas tentativas e exceções. Não foram fornecidos baseline medido nem escala operacional.

## Abordagem

O conjunto de funcionalidades descrito inclui controles para executar, repetir em loop e parar, condições de espera, fila de tarefas enquanto um loop está em execução, reinício após erro e logs detalhados. As tarefas relacionadas a pedidos incluem envio D-1 e envio parcial a partir do Excel via SAP e Outlook, geração de PDF, prevenção de duplicados por dia e arquivamento por número do pedido. O escopo também descreve um relatório `Pedido|E-mail|Status`, snapshots de desempenho de filiais por região com validação de filtros e prevenção de duplicados, além de downloads do histórico de uso de relatórios. A lista registra as funcionalidades informadas; não afirma que todas estejam ativas.

## Fluxo de dados e arquitetura

Em alto nível, o Excel fornece ou recebe informações de tarefas e pedidos; o Python coordena a execução e as condições de espera; o SAP GUI é usado nas etapas relacionadas ao SAP; e o Outlook dá suporte às tarefas de e-mail. O fluxo pode gerar PDFs, produzir o relatório `Pedido|E-mail|Status` e arquivar por número do pedido. Snapshots regionais e downloads do histórico de uso de relatórios também fazem parte do escopo descrito. Os controles de execução, a fila durante o loop, o comportamento de reinício e os logs detalhados apoiam o gerenciamento das tarefas. Interfaces, esquemas e topologia de implantação não foram informados.

**Fluxo ilustrativo:** entradas e solicitações no Excel → orquestração em Python → interações com SAP GUI → saídas no Excel/relatórios → tarefas de PDF e Outlook → arquivo por número do pedido e logs.

## Decisões técnicas

A orquestração evoluiu de Power Automate Desktop e VBScript/script do SAP GUI para Python. A stack informada inclui pywin32/COM e Playwright, com PyInstaller para empacotamento. Essas escolhas se alinham à automação desktop e à coordenação entre os aplicativos citados; a responsabilidade específica de cada biblioteca e a configuração do empacotamento não foram documentadas. As credenciais ficam somente em memória e nunca devem ser incluídas em exemplos ou artefatos.

## Evidências e resultado

O entregável descrito é o escopo de um hub de automação desktop com controles de execução, fluxos de pedidos e relatórios, prevenção de duplicados, arquivamento, fila, reinício e logs. Não foram fornecidos resultados de testes, evidências de implantação, escala ou resultados medidos. **[IMPACTO A PREENCHER COM EVIDÊNCIAS VERIFICADAS]**

- Página do case: [Hub de automação P4](https://viniciusfreitas0.github.io/cases/p4-automation-hub/)
- Diagrama do fluxo: [PNG](docs/workflow.png) · [Fonte Mermaid](docs/workflow.mmd)
- Executor mock seguro: [mock_runner.py](examples/mock_runner.py) · [entrada sintética](samples/automation_input_synthetic.csv)

O executor mock grava somente um resultado simulado local; não acessa SAP, Outlook, credenciais ou e-mails reais. Os arquivos são ilustrativos e não comprovam uma integração ativa.

## Privacidade, limitações e reprodutibilidade

Todos os dados de exemplo deste case são **100% sintéticos**. Não use nomes reais, credenciais, caminhos de arquivos ou URLs de sistemas. Não há credenciais de sistemas externos nem código ativo de SAP/Outlook incluídos. A descrição não confirma quais funcionalidades listadas estão implantadas ou testadas, e não reivindica empresa, fornecedor, data, volume, economia ou resultado de desempenho.

Um roteiro local seguro pode consultar o diagrama do fluxo, executar o mock runner com entradas sintéticas e revisar a saída simulada. Ele não automatiza SAP GUI, Excel, Outlook, endpoints externos ou credenciais de produção. O exemplo não inclui arquivo de dependências nem configuração de implantação e não é uma reprodução pronta para produção.

---

**Portfolio / Portfólio:** [https://viniciusfreitas0.github.io/](https://viniciusfreitas0.github.io/) · **LinkedIn:** [https://www.linkedin.com/in/vinicius-de-freitas-ventura-4ba64320a/](https://www.linkedin.com/in/vinicius-de-freitas-ventura-4ba64320a/)
