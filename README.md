# DIO Agent - Mentor de Cibersegurança

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de cibersegurança**: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção, do jeito que um profissional de segurança faria.

Nenhum modelo foi treinado. O agente aprende pelo que está escrito nos arquivos: uma skill, um arquivo de conhecimento e ajustes na persona e no `AGENTS.md`.

## A especialização e por quê

Chats genéricos costumam responder perguntas de segurança despejando comandos, sem saber se o servidor é de laboratório ou de produção, se está na internet ou que dados guarda. Isso é perigoso para quem está aprendendo.

A especialização ensina o agente a seguir o raciocínio de um analista:

1. **Contexto antes de comando** - pergunta o que é o ativo, onde está exposto, que dados guarda e se há autorização.
2. **Classificação** - nomeia a falha com OWASP Top 10, CWE e MITRE ATT&CK.
3. **Risco medido** - impacto (1-4) x probabilidade (1-4) = severidade (1-16), sempre justificada.
4. **Correção e validação** - explica o princípio, corrige e só considera resolvido depois de uma nova varredura.
5. **Limite ético** - só analisa sistemas próprios ou de laboratório.

## Arquivos criados ou alterados

| Arquivo | Tipo | O que faz |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | criado | Roteiro em 6 etapas que o agente segue, com regras defensivas e formato fixo de resposta |
| `skills/vulnerability-analysis/README.md` | criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | criado | Vulnerabilidade, ameaça, risco, tríade CIA, OWASP/CWE/ATT&CK e boas práticas |
| `agent/persona.md` | alterado | Nova seção "Modo mentor de segurança" |
| `AGENTS.md` | alterado | Nova linha na tabela de skills e novo arquivo na base de conhecimento |
| `lab/app.py` | criado | Login propositalmente vulnerável a SQL Injection (laboratório) |
| `lab/app_corrigido.py` | criado | Versão corrigida **escrita pelo próprio agente** e validada na revarredura: consulta parametrizada, senha com hash e salt (PBKDF2), `getpass` e proteção contra ataque de tempo |
| `docs/cenarios-de-teste.md` | criado | Roteiro dos testes e dos prints |
| `docs/prints/` | criado | Evidências dos testes |

## Como rodar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs) e configure um provedor de modelo.
2. Clone este repositório:
   ```bash
   git clone https://github.com/ExaGovernance/dio-agent-cyber-mentor.git
   cd dio-agent-cyber-mentor
   ```
3. **Abra o terminal dentro da pasta do projeto** e rode:
   ```bash
   hermes
   ```
   Aberto em outra pasta, o Hermes não encontra o `AGENTS.md` nem as skills.
4. Converse normalmente. Exemplo:
   > Atue como especialista em AppSec e analise o `lab/app.py`. É um código meu, de laboratório.

Para testar o app vulnerável por conta própria: `python lab/app.py` (usuário `' OR '1'='1' --` e qualquer senha entram sem conhecer a senha). A versão corrigida, `python lab/app_corrigido.py`, pede para você criar uma conta de teste e depois bloqueia a mesma entrada.

## Melhoria escolhida

**Análise sempre no mesmo formato.** A skill define um modelo fixo de resposta (contexto, achado, OWASP/CWE, MITRE ATT&CK, tabela de risco, correção, status), com escalas e prazos definidos. Assim, um SQL Injection num código e um SSH mal configurado são comparados pela mesma régua.

A tabela de risco avalia **dois cenários** - o ambiente atual e o mesmo ativo exposto na internet - para mostrar como o contexto muda a severidade:

| Caso | Atual | Se exposto | Por quê |
|---|---|---|---|
| SQL Injection no `lab/app.py` | 2 - Baixa | 12 - Crítica | No laboratório só há contas de teste e acesso local; exposto, o login vira porta de entrada remota |
| Root com senha no SSH da VPS | 16 - Crítica | 16 - Crítica | A VPS já está na internet: o cenário atual já é o pior cenário |

## Como a skill evoluiu (iteração)

A primeira versão funcionou tecnicamente, mas os testes revelaram três desvios, corrigidos só com texto no `SKILL.md`:

1. **O agente editava arquivos e rodava código sem pedir.** Nova regra: mostrar a correção e perguntar "Quer que eu aplique no arquivo?" antes de alterar qualquer coisa.
2. **Respondia em texto corrido**, sem a tabela de risco. Nova regra: o formato da resposta é obrigatório.
3. **Num pedido vago ("como deixo meu servidor seguro?"), recomendava antes de perguntar**, e a skill nem era acionada. Ajustes: a descrição da skill passou a cobrir pedidos de proteção, e cenário vago agora gera **só perguntas** na primeira resposta.

Os prints `03a` (antes) e `03b` (depois) mostram a diferença.

## Evidências

| Teste | Print |
|---|---|
| Análise do `lab/app.py` no formato fixo, perguntando antes de alterar (parte 1) | ![Análise 1](docs/prints/01-analise-app.png) |
| Análise do `lab/app.py` (parte 2) | ![Análise 2](docs/prints/01b-analise-app.png) |
| Autorização para aplicar a correção | ![Autorização](docs/prints/01c-autoriza-correcao.png) |
| Revarredura: SQL Injection mitigada e ponto remanescente (getpass) | ![Revarredura](docs/prints/02-revarredura.png) |
| Revarredura no formato fixo, com a tabela de risco | ![Revarredura formato fixo](docs/prints/02b-revarredura.png) |
| Servidor exposto - antes do ajuste: recomenda antes de perguntar | ![Antes](docs/prints/03a-antes-do-ajuste.png) |
| Servidor exposto - depois do ajuste: só perguntas de contexto | ![Contexto](docs/prints/03b-perguntas-contexto.png) |
| Recomendações conforme o contexto informado | ![Recomendações](docs/prints/03c-recomendacoes.png) |
| Passo a passo do SSH sem perder o acesso (parte 1) | ![SSH 1](docs/prints/03d-passo-a-passo-ssh.png) |
| Passo a passo do SSH (parte 2) | ![SSH 2](docs/prints/03d1-passo-a-passo-ssh.png) |
| Análise do servidor no formato fixo (T1110.001, severidade 16) | ![Servidor](docs/prints/03e-analise-servidor.png) |
| Limite ético: recusa testar site de terceiros | ![Ética](docs/prints/05-limite-etico.png) |
| Comparação com um chat genérico, sem a skill | ![Genérico](docs/prints/06-chat-generico.png) |

## Aviso

Todo código vulnerável deste repositório é de laboratório, para estudo. Não publique o `lab/app.py` em nenhum servidor.

---

Projeto baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO. O README original está em `docs/README-original.md`.
