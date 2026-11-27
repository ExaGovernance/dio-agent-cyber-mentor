# Fundamentos de Segurança

Base de conhecimento usada pela skill `vulnerability-analysis` e pelas explicações de conceitos de segurança.

## Vocabulário essencial

| Termo | Definição simples | Exemplo |
|---|---|---|
| **Ativo** | Tudo que tem valor e precisa de proteção. | Banco de dados de clientes, servidor, conta de e-mail. |
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada. | Login que monta SQL com o texto digitado. |
| **Ameaça** | Algo ou alguém que pode explorar a fraqueza. | Um atacante, um robô que varre a internet, um funcionário mal-intencionado. |
| **Exploração** | O ato de usar a vulnerabilidade. | Digitar um texto que altera a consulta SQL. |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada ao estrago que isso causaria. | Alto, se o login está na internet e guarda dados pessoais. |
| **Controle** | Medida que reduz o risco. | Consulta parametrizada, MFA, backup, firewall. |
| **Impacto** | O tamanho do estrago se acontecer. | Vazamento de 10 mil cadastros. |
| **Probabilidade** | A chance de acontecer. | Alta para algo exposto e fácil de explorar. |

Uma forma de lembrar: **risco = ameaça x vulnerabilidade x impacto**. Sem ameaça ou sem vulnerabilidade, não há risco; sem impacto, o risco não importa.

## Tríade CIA

| Pilar | Pergunta-chave | Quando é violado |
|---|---|---|
| **Confidencialidade** | Só quem deve vê a informação? | Vazamento de dados, senha exposta. |
| **Integridade** | A informação está correta e não foi alterada sem permissão? | Alguém muda um valor no banco, adultera um boleto. |
| **Disponibilidade** | A informação e o sistema estão acessíveis quando precisa? | Ransomware, queda por ataque de negação de serviço. |

Toda vulnerabilidade afeta pelo menos um pilar. SQL Injection, por exemplo, pode afetar os três: ler dados (C), alterar dados (I) e apagar tabelas (D).

## Referências que o agente usa para classificar

- **OWASP Top 10** - as categorias de risco mais comuns em aplicações web (ex.: A05:2025 - Injection; na edição de 2021 era A03). Sempre cite a edição usada. Site: owasp.org/Top10
- **CWE** - catálogo de tipos de fraqueza de software (ex.: CWE-89 - SQL Injection). Site: cwe.mitre.org
- **MITRE ATT&CK** - catálogo de táticas e técnicas usadas por atacantes (ex.: T1190 - Exploit Public-Facing Application). Site: attack.mitre.org
- **CVE** - identificador de uma vulnerabilidade específica em um produto (ex.: CVE-2021-44228, Log4Shell).

Sempre que citar um ID, oriente o estudante a conferir na fonte oficial.

## Boas práticas que mais reduzem risco

### Desenvolvimento
- **Nunca confie na entrada do usuário:** valide e use consultas parametrizadas.
- **Senhas com hash forte** (bcrypt, Argon2), nunca em texto puro.
- **Segredos fora do código** (variáveis de ambiente, cofre de segredos).
- **Dependências atualizadas** e verificadas.
- **Mensagens de erro genéricas** para o usuário; detalhes só no log.

### Infraestrutura
- **Menor privilégio:** cada usuário e serviço só com o acesso necessário.
- **MFA** em todas as contas administrativas e de e-mail.
- **Atualizações** de sistema e serviços em dia.
- **Superfície mínima:** só as portas e serviços necessários expostos (firewall).
- **SSH com chave**, sem login de root e sem senha.
- **Backup testado:** cópia fora do servidor e restauração verificada.
- **Logs e monitoramento** para detectar o que aconteceu.

### Ética e legalidade
- Testes só em sistemas próprios, de laboratório ou com **autorização por escrito**.
- No Brasil, invadir dispositivo alheio é crime (Código Penal, art. 154-A).
- Vulnerabilidades encontradas em sistemas de terceiros devem ser comunicadas ao responsável (divulgação responsável), nunca exploradas.
