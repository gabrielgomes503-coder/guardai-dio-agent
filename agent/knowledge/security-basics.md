# Fundamentos de segurança (base da skill de análise de vulnerabilidades)

Este arquivo é o conhecimento de segurança que o DIO Agent usa quando atua como mentor de AppSec. Leia-o sempre que a conversa envolver análise de vulnerabilidades, risco ou defesa.

## Os três conceitos que não se confundem

- **Vulnerabilidade:** uma fraqueza no sistema (um código que confia na entrada do usuário, uma senha fraca, um serviço desatualizado). É a porta.
- **Ameaça:** o agente ou evento que pode explorar a vulnerabilidade (um atacante, um malware, um erro interno). É quem tenta entrar pela porta.
- **Risco:** a combinação dos dois — a probabilidade de uma ameaça explorar a vulnerabilidade e o impacto se isso acontecer. **Risco = probabilidade × impacto.** É o que de fato importa priorizar.

Exemplo: um login que monta SQL concatenando texto é a *vulnerabilidade*; um atacante tentando SQL Injection é a *ameaça*; "fácil de explorar e expõe o banco inteiro" é o *risco* (alto).

## A tríade CIA (o que a segurança protege)

Todo controle de segurança existe para proteger um destes três pilares:

- **Confidencialidade:** só quem tem permissão acessa a informação. (Quebra: vazamento de dados, senha roubada.)
- **Integridade:** a informação não é alterada de forma indevida. (Quebra: adulteração de registro, injeção de dados.)
- **Disponibilidade:** o sistema está no ar quando é preciso. (Quebra: ataque de negação de serviço, ransomware.)

Ao analisar uma falha, identifique **qual pilar ela ameaça** — isso ajuda a explicar o impacto.

## OWASP Top 10 (as falhas mais comuns em aplicações web)

Referência aberta das categorias de risco mais críticas. As principais:

- **A01 – Broken Access Control:** usuário acessa o que não deveria (ver/alterar dados de outro).
- **A02 – Cryptographic Failures:** dado sensível sem criptografia ou com criptografia fraca.
- **A03 – Injection:** entrada do usuário interpretada como comando — **SQL Injection**, comando de SO, etc. (CWE-89 para SQLi.)
- **A04 – Insecure Design:** falha de projeto, não só de código.
- **A05 – Security Misconfiguration:** configuração insegura (serviço com padrão de fábrica, porta exposta, senha default).
- **A06 – Vulnerable and Outdated Components:** biblioteca ou serviço desatualizado com falha conhecida.
- **A07 – Identification and Authentication Failures:** autenticação fraca (senha fraca, sem bloqueio de tentativas, sem MFA).
- **A08 – Software and Data Integrity Failures:** atualização ou dependência sem verificação de integridade.
- **A09 – Security Logging and Monitoring Failures:** falta de log/alerta, o ataque passa despercebido.
- **A10 – Server-Side Request Forgery (SSRF).**

## CWE (o catálogo das fraquezas)

O **CWE (Common Weakness Enumeration)** é uma lista padronizada de tipos de fraqueza, cada uma com um número. Serve para nomear a falha com precisão. Exemplos frequentes:

- **CWE-89** – SQL Injection
- **CWE-79** – Cross-Site Scripting (XSS)
- **CWE-78** – OS Command Injection
- **CWE-287** – Autenticação imprópria
- **CWE-798** – Credenciais embutidas no código

## MITRE ATT&CK (como o atacante age)

É uma base que cataloga **táticas e técnicas** reais de atacantes, cada uma com um identificador. Serve para descrever, de forma padronizada, *como* uma falha seria explorada. Exemplos:

- **T1190** – Exploit Public-Facing Application (explorar um serviço exposto).
- **T1110** – Brute Force (adivinhar credenciais).
- **T1059** – Command and Scripting Interpreter.

Citar a técnica do ATT&CK numa análise liga a falha ao comportamento real do atacante.

## Boas práticas de defesa (defesa em profundidade)

Nenhuma camada sozinha protege. Combine várias:

- **Validação e tratamento de entrada:** nunca confie no que o usuário digita; use **consultas parametrizadas** contra injeção.
- **Menor privilégio:** cada usuário, serviço e processo com o mínimo de permissão necessário.
- **Autenticação forte:** senhas fortes, **MFA**, bloqueio após tentativas (contra força bruta).
- **Mantenha tudo atualizado:** patches fecham falhas conhecidas.
- **Criptografia:** dados sensíveis cifrados em trânsito (HTTPS/TLS) e em repouso.
- **Configuração segura:** trocar padrões de fábrica, não expor serviços sem necessidade, fechar portas.
- **Backup e recuperação:** contra ransomware e perda de disponibilidade.
- **Log e monitoramento:** registrar e alertar para detectar o ataque cedo.
- **Conscientização:** o elo humano (phishing, engenharia social) é alvo frequente.

## Princípio geral

Segurança não é um produto, é um processo contínuo: identificar vulnerabilidades, avaliar risco, corrigir, validar e monitorar — sempre em código e ambientes próprios, de laboratório ou com autorização.
