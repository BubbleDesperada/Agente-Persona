# DIO Agent — Especialização em AppSec (Mentor de Vulnerabilidades)

Este repositório é uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
(executado via Hermes), especializado para atuar como um **mentor de
segurança de aplicações (AppSec)**: em vez de responder direto, o agente
entende o contexto, avalia impacto/probabilidade/severidade e só então
orienta a correção — como um profissional de segurança faria numa revisão de
código.

## A especialização e por quê

Escolhi especializar o agente em **análise de vulnerabilidades de código**
porque é o ponto de partida mais direto para quem está aprendendo AppSec:
dado um trecho de código, aprender a *nomear* a falha, *entender* o
mecanismo e *raciocinar* sobre risco (não só copiar uma correção) é a
habilidade central de quem revisa segurança profissionalmente.

A decisão de projeto mais importante foi fazer da skill um **roteiro de
processo**, não uma lista de respostas prontas: o `SKILL.md` instrui o
agente a perguntar contexto antes de agir, estruturar a análise em
impacto/probabilidade/severidade, citar a tríade CIA e o MITRE ATT&CK, e
nunca sugerir comandos de ataque sem antes confirmar que o cenário é
legítimo (laboratório próprio, ambiente autorizado).

## Arquivos criados/alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | O roteiro que o agente segue: regras do processo, formato de saída, o que a skill não faz |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Conceitos de base: vulnerabilidade, ameaça, risco, tríade CIA, boas práticas, referência ao MITRE ATT&CK |
| `agent/persona-trecho.md` | Trecho para colar em `agent/persona.md` do repositório base, definindo a postura de mentor |
| `AGENTS-trecho.md` | Linha para a tabela de skills do `AGENTS.md` do repositório base |
| `lab/app.py` | Código de laboratório com SQL Injection proposital, usado para testar o agente |
| `lab/app_corrigido.py` | Versão corrigida com consulta parametrizada, usada na etapa de validação |

> Nota: `persona-trecho.md` e `AGENTS-trecho.md` existem como arquivos
> separados neste repositório de evolução para deixar claro o que foi
> *adicionado*; ao aplicar num clone completo do `dio-agent`, o conteúdo
> deles é colado dentro dos arquivos originais `agent/persona.md` e
> `AGENTS.md`.

## Como rodar

1. Clone o repositório base: `git clone https://github.com/digitalinnovationone/dio-agent`
2. Copie as pastas `skills/vulnerability-analysis/` e `agent/knowledge/` deste
   repositório para dentro do clone do `dio-agent`.
3. Cole o conteúdo de `agent/persona-trecho.md` em `agent/persona.md`, e a
   linha de `AGENTS-trecho.md` na tabela de skills do `AGENTS.md`.
4. Copie `lab/app.py` e `lab/app_corrigido.py` para a raiz do projeto (ou uma
   subpasta `lab/`).
5. Abra um terminal **dentro da pasta do projeto** (passo fácil de esquecer —
   o Hermes só enxerga os arquivos se for aberto ali) e rode o Hermes
   conforme a documentação do `dio-agent`.
6. Teste com:
   ```
   Estou com esse app.py de laboratório, pode analisar como especialista em
   AppSec? Me explica a falha, como seria explorada, qual técnica do MITRE
   ATT&CK se aplica, e como corrigir.
   ```
7. Depois de aplicar a correção (`app_corrigido.py`), peça uma nova
   varredura para confirmar que o SQL Injection foi mitigado.

## Melhoria escolhida

Entre as sugestões de evolução, priorizei deixar a **análise sempre no mesmo
formato** (impacto, probabilidade, severidade, CIA, MITRE ATT&CK, correção,
validação) — isso está formalizado na seção "Formato de saída sugerido" do
`SKILL.md`. Isso permite comparar vulnerabilidades diferentes de forma
consistente, o que é exatamente o que um relatório de pentest ou uma
ferramenta de gestão de vulnerabilidades reais fazem.

## Validação do laboratório

O código vulnerável (`lab/app.py`) foi testado localmente: o payload
`admin' --` como usuário (com qualquer senha) autentica com sucesso,
confirmando o SQL Injection. Na versão corrigida (`lab/app_corrigido.py`),
o mesmo payload falha, e apenas as credenciais reais (`admin` /
`senha_super_secreta`) autenticam — confirmando que a consulta parametrizada
mitiga a falha.

## Estrutura do repositório

```
dio-agent-security/
├── README.md
├── AGENTS-trecho.md
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona-trecho.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── lab/
│   ├── app.py
│   └── app_corrigido.py
└── images/          # prints da análise do agente (adicionar)
```
