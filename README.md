# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

---

## 🛡️ GuardAI — especialização em AppSec (Projeto Final do Bootcamp)

> Projeto Final do Bootcamp **Santander – Cibersegurança do Zero à Prática (DIO)**, por **Gabriel Gomes Moura**.

![Bootcamp Santander](https://img.shields.io/badge/Bootcamp-Santander%20%7C%20DIO-EC0000?style=for-the-badge&logo=santander&logoColor=white)
![Projeto Final](https://img.shields.io/badge/Projeto-Final-6C47FF?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OWASP Top 10](https://img.shields.io/badge/OWASP-Top%2010-000000?style=for-the-badge&logo=owasp&logoColor=white)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE-ATT%26CK-C8102E?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2EA44F?style=for-the-badge)

Este repositório parte do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e o **especializa num mentor de AppSec**: o **GuardAI**. Em vez de responder direto, ele conduz uma análise de segurança como um profissional faria — entende o contexto, encontra a falha, classifica o risco com critério e orienta a correção. **Nenhum modelo foi treinado:** toda a especialização é feita com arquivos (skill, conhecimento e persona).

### 🔁 A narrativa: do atacante ao defensor

No bootcamp eu construí o **lado atacante** — um laboratório de brute force com Medusa e Kali, que invade um Metasploitable ([repositório](https://github.com/gabrielgomes503-coder/brute-force-medusa-kali)). O GuardAI é o **lado defensor** dessa mesma jornada: um agente que **encontra e explica as vulnerabilidades** antes que um atacante o faça. Atacar para aprender, defender para proteger.

### Como funciona

```mermaid
flowchart TD
    U["Estudante pede uma analise de seguranca"] --> A["AGENTS.md (fonte unica de verdade)"]
    A --> P["agent/persona.md (persona AppSec: contexto antes de agir)"]
    A --> S["skills/vulnerability-analysis (roteiro + saida padronizada)"]
    A --> K["agent/knowledge/security-basics.md (CIA, OWASP, CWE, MITRE)"]
    P --> R["Analise profissional: falha, risco e correcao"]
    S --> R
    K --> R
```

### O que eu dei ao agente, e por quê

| Arquivo | O que é | Por quê |
|---------|---------|---------|
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: o roteiro que o agente segue para analisar segurança | Dá um processo de AppSec profissional, com **saída padronizada** (impacto, probabilidade, severidade) |
| `skills/vulnerability-analysis/README.md` | Explica a skill para pessoas | Documentação |
| `skills/cve-lookup/` (SKILL + README) | Skill de consulta de CVE **(v2)** | Busca CVEs **ao vivo** (NVD/OSV/GitHub Advisories) com nota CVSS e versão que corrige — mantém o agente atualizado |
| `agent/knowledge/cve-cvss.md` | Conhecimento sobre CVE e CVSS **(v2)** | Como ler a nota e as faixas de severidade |
| `agent/knowledge/security-basics.md` | Base de conhecimento de segurança | Vulnerabilidade/ameaça/risco, **tríade CIA**, OWASP Top 10, CWE, MITRE ATT&CK |
| `agent/persona.md` | Trecho de persona de AppSec | Faz o agente **pedir contexto antes de agir**, como um especialista |
| `AGENTS.md` | Linha na tabela de skills + no conhecimento | Faz o agente **saber quando** usar a skill |
| `exemplos-appsec/app.py` | Login com SQL Injection (CWE-89) | Código vulnerável para o agente analisar |
| `exemplos-appsec/app_corrigido.py` | Versão com consulta parametrizada | Para **validar** que a falha foi mitigada |

### A melhoria que escolhi

**Saída padronizada de risco.** A skill sempre fecha a análise com o mesmo quadro (vulnerabilidade, técnica MITRE ATT&CK, impacto, probabilidade, severidade), para que casos diferentes possam ser comparados — como num relatório de pentest profissional.

### 🆕 Evolução (v2) — consulta de CVE ao vivo

Para o agente ficar **atualizado com o mercado**, adicionei a skill `cve-lookup`: quando aparece um componente com versão (ex.: "OpenSSH 4.7"), ele **consulta ao vivo** as bases oficiais (NVD, OSV.dev, GitHub Advisories) e traz o **CVE-ID**, a nota **CVSS** e a **versão que corrige**. A sacada é consultar a fonte na hora, em vez de guardar uma lista que envelhece — assim o GuardAI acompanha o que é descoberto de novo. Acompanha o arquivo de conhecimento `agent/knowledge/cve-cvss.md`, que ensina a ler a nota CVSS.

**Rigor anti-alucinação (v3):** a skill exige o **link direto de cada CVE** (a página real no NVD, não o catálogo genérico) e manda **verificar antes de afirmar** — se não dá para confirmar a página específica, a entrada é marcada como "⚠️ não confirmado". Porque até uma IA de segurança pode gerar um CVE-ID convincente que não existe: confie, mas verifique.

### ▶️ Como rodar

1. Instale um harness compatível com `AGENTS.md` (ver a seção **Comece em 3 passos** abaixo). No bootcamp usamos o **Hermes**, mas qualquer um da lista funciona.
2. Abra **a pasta deste projeto** no harness (o terminal precisa estar aberto nela, senão o agente não acha os arquivos).
3. Converse naturalmente. Para ver a especialização em ação, peça:
   > "Age como especialista em AppSec e faz uma análise de segurança do arquivo `exemplos-appsec/app.py`."
4. Depois de corrigir, valide com `exemplos-appsec/app_corrigido.py`.

### 🖼️ Evidências

Testes rodados com o GuardAI no harness (Google Antigravity), sobre `exemplos-appsec/app.py`.

**1. Análise de segurança completa** — o agente identifica o SQL Injection, cita OWASP/CWE e MITRE ATT&CK, e ainda encontra duas falhas de bônus (senha em texto puro e credenciais vazando no log):

![Identificação da vulnerabilidade](images/01-analise-identificacao.png)

**2. Quadro de risco padronizado e correção** — a saída sempre no mesmo formato (impacto, probabilidade, severidade) e o código reescrito com consulta parametrizada:

![Quadro de risco e correção](images/02-risco-e-correcao.png)

**3. Validação e tríade CIA** — como validar a mitigação e qual pilar de segurança a falha ameaça:

![Validação e CIA](images/03-validacao-e-cia.png)

**4. Contexto antes de agir** — pedindo ajuda com um cenário vago ("servidor Ubuntu exposto"), o agente **não despeja comandos**: pergunta o contexto primeiro, como um profissional faria. Esse é o comportamento que diferencia o GuardAI de um chat genérico:

![Agente pedindo contexto antes de agir](images/04-contexto-antes-de-agir.png)

---

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Revisa código, configuração ou um cenário com olhar de AppSec e classifica o risco | "Dá uma olhada de segurança nesse meu login em Python?" |
| [Consulta de CVE](skills/cve-lookup/SKILL.md) | Busca vulnerabilidades conhecidas (CVE/CVSS) de um componente versionado, ao vivo | "O OpenSSH 4.7 tem CVE conhecido?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
