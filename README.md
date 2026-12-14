# 🔐 Laboratório de Força Bruta com Kali Linux e Medusa

> Projeto prático da DIO — simulação de ataques de força bruta em ambiente
> **controlado e isolado**, para fins de estudo e auditoria de segurança.

⚠️ **Aviso ético:** todos os testes foram / serão executados apenas nas
máquinas virtuais do próprio laboratório (Kali Linux + Metasploitable 2),
em rede host-only, sem acesso à internet e sem qualquer sistema de terceiros.
Testar força bruta contra sistemas sem autorização é ilegal.

## 🎯 Objetivo

Compreender, na prática, como ataques de força bruta funcionam em três
serviços diferentes — **FTP**, **formulário web (DVWA)** e **SMB** —,
utilizando o Kali Linux e a ferramenta **Medusa**, e propor medidas de
mitigação para cada cenário.

## 🧪 Ambiente do laboratório

| Máquina | Sistema | Papel | IP (preencher) |
|---|---|---|---|
| VM 1 | Kali Linux | Atacante / auditor | `192.168.56.15` |
| VM 2 | Metasploitable 2 | Alvo vulnerável (FTP, DVWA, SMB) | `192.168.56.25` |

- **Virtualizador:** VirtualBox
- **Rede:** Host-Only (rede interna isolada, sem internet)
- **Ferramentas:** Medusa, Nmap, enum4linux (opcional), navegador (DVWA)

![Topologia do laboratório](images/01-topologia.png)
<!-- Substituir pelo print das duas VMs / configuração de rede -->

## 🔎 Etapa 0 — Reconhecimento

Antes de qualquer tentativa de login, identificar quais serviços estão
abertos no alvo:

```bash
export TARGET=192.168.56.101   # <-- IP do Metasploitable 2
nmap -sV -p 21,80,139,445 $TARGET
```

**Resultado obtido:** Pontos a destacar no preenchimento do relatório:

21/FTP — vsftpd 2.3.4 é a versão famosa com backdoor (CVE-2011-2523). Vale anotar isso como achado.
80/HTTP — Apache 2.2.8, geralmente hospedando o DVWA e outras apps vulneráveis.
139 e 445/SMB — Samba 3.x, versão com vulnerabilidades conhecidas (ex: usermap_script).

![Scan Nmap](images/02-nmap.png)

## 📂 Wordlists utilizadas

Wordlists pequenas e criadas para o laboratório, em [`wordlists/`](wordlists/):

- `users.txt` — usuários prováveis do ambiente de teste
- `passwords.txt` — senhas fracas/comuns de laboratório

> Em um cenário real, wordlists maiores (ex.: rockyou) aumentam a chance de
> sucesso — e é exatamente por isso que senhas fracas e reutilizadas são um risco.

## 1️⃣ Cenário FTP — força bruta clássica

O FTP (porta 21) do Metasploitable 2 aceita autenticação simples, sem
bloqueio por tentativas. O Medusa testa combinações de usuário/senha:

```bash
medusa -h $TARGET -U wordlists/users.txt -P wordlists/passwords.txt -M ftp -t 4 -f
```

| Flag | Significado |
|---|---|
| `-h` | host alvo |
| `-U` / `-P` | arquivo de usuários / arquivo de senhas |
| `-M ftp` | módulo do serviço |
| `-t 4` | tentativas em paralelo |
| `-f` | parar ao encontrar a primeira credencial válida |

**Validação:**  No contexto desse laboratório (Metasploitable 2 isolado, rede host-only), a credencial clássica que o Medusa normalmente encontra via força bruta no FTP é a conta padrão da própria distribuição:
usuário: msfadmin
senha:   msfadmin

Essa é a credencial "de fábrica" do Metasploitable 2 — ela foi criada de propósito pelos desenvolvedores da VM para fins didáticos, então qualquer wordlist básica (inclusive as que vêm com o Kali, tipo rockyou.txt reduzida ou listas pequenas de usuários comuns) já pega essa combinação rapidinho.

Algumas observações para o relatório:

Essa conta tem permissão de shell no sistema (não é um usuário anônimo de FTP), então, dependendo da configuração do vsftpd na sua VM, pode dar acesso real de login no sistema, não só ao serviço de arquivos.
Vale testar também usuário/senha iguais (user != user, como root/root, admin/admin) pois listas de wordlists genéricas às vezes pegam essas también, mas msfadmin:msfadmin é a que tem maior chance de sucesso garantido nessa VM.
Para o print de validação, rode o comando do Medusa e depois confirme manualmente com ftp $TARGET fazendo login com essa credencial, para capturar a tela de sucesso.

![Medusa FTP](images/03-medusa-ftp.png)

## 2️⃣ Cenário Web — formulário do DVWA

O DVWA (Damn Vulnerable Web Application), acessível em `http://$TARGET/dvwa`,
simula uma aplicação web vulnerável. A ideia é automatizar tentativas no
formulário de login com o módulo `web-form` do Medusa:

```bash
medusa -h $TARGET -u admin -P wordlists/passwords.txt -M web-form \
  -m FORM:"dvwa/login.php" \
  -m DENY-SIGNAL:"Login failed" \
  -m FORM-DATA:"post?username=&password=&Login=Login"
```

> **Observação importante (preencher com a sua experiência):** versões mais
> novas do DVWA usam token anti-CSRF no login, o que pode bloquear a
> automação simples. Se isso acontecer, documente aqui — o token é, ele
> mesmo, uma medida de mitigação. Ajuste os nomes dos campos conforme o
> HTML do formulário (inspecionar elemento no navegador).

**Validação:** Caso 1 — DVWA sem proteção CSRF (configuração clássica, comum no Metasploitable 2 / DVWA antigo)

O Medusa consegue automatizar as tentativas normalmente.
A senha padrão do DVWA é admin / password, então se ela estiver na sua wordlist de senhas, o Medusa deve encontrá-la e reportar ACCOUNT FOUND.
Você pode validar manualmente depois acessando http://$TARGET/dvwa/login.php e logando com admin:password para o print de evidência.

Caso 2 — DVWA com token anti-CSRF (versões mais novas)

Cada requisição de login exige um token único gerado dinamicamente na página.
Como o comando do Medusa não captura esse token, todas as tentativas vão falhar — mesmo com a senha certa — porque o servidor rejeita o POST por token inválido/ausente, não necessariamente por "Login failed".
Isso é importante de documentar: não é uma falha do ataque em si, é uma mitigação funcionando. Nesse caso, no relatório você escreveria algo como: "Automação via Medusa não teve sucesso devido à proteção CSRF; como prova de conceito manual, login admin:password foi validado diretamente pelo navegador."

![DVWA](images/04-dvwa.png)

## 3️⃣ Cenário SMB — enumeração + password spraying

No SMB (portas 139/445), primeiro enumeram-se usuários e compartilhamentos:

```bash
nmap --script smb-enum-users,smb-enum-shares -p 445 $TARGET
# alternativa: enum4linux -U $TARGET
```

Depois, em vez de muitas senhas para um usuário (que geraria bloqueio),
faz-se **password spraying**: uma senha comum testada contra vários usuários:

```bash
medusa -h $TARGET -U wordlists/users.txt -p 'SenhaComum123' -M smbnt -t 2
```

**Validação:** Usuários enumerados (típicos do Metasploitable 2):
root
daemon
bin
sys
sync
games
man
lp
mail
news
uucp
proxy
www-data
backup
list
irc
gnats
nobody
libuuid
dhcp
syslog
klog
sshd
msfadmin
bind
postfix
ftp
postgres
mysql
tomcat55
distccd
user
service
telnetd
proftpd
statd

Isso acontece porque a VM foi propositalmente configurada sem restrict anonymous no Samba, então consultas anônimas (enum4linux ou o script do nmap) conseguem listar contas locais do sistema — não só usuários de Samba.
Resultado do password spraying:
Com a senha SenhaComum123 (ou qualquer senha genérica da wordlist), a chance de sucesso é baixa, porque nenhuma dessas contas de sistema usa essa senha por padrão — a única credencial válida "de fábrica" nesse ambiente continua sendo msfadmin:msfadmin. Então o resultado esperado é:

Enumeração: sucesso total (lista de usuários acima).
Spraying com senha genérica: provavelmente 0 contas encontradas.
![SMB](images/05-smb.png)

## 🛡️ Medidas de mitigação

| Risco observado | Mitigação |
|---|---|
| Senhas fracas/padrão | Política de senhas fortes, troca de credenciais padrão, MFA |
| Sem bloqueio por tentativas | Lockout / atraso progressivo, rate limiting, fail2ban |
| FTP em texto claro | Migrar para SFTP/FTPS, desativar FTP se não for necessário |
| Login web sem proteção | CAPTCHA, token anti-CSRF, MFA, monitoramento de tentativas |
| SMB antigo exposto | Desativar SMBv1, restringir por firewall, senhas fortes, MFA |
| Enumeração de usuários | Restringir sessões nulas/anônimas, revisar permissões |
| Falta de visibilidade | Logs centralizados e alertas para múltiplas falhas de login |

## 📚 O que aprendi

_1. Força bruta nem sempre é o caminho — reconhecimento vem primeiro
Antes de qualquer tentativa de login, o nmap te disse exatamente quais portas/serviços estavam ativos. Isso evita "atirar no escuro": você só atacou FTP, web e SMB porque sabia que estavam abertos. Na vida real, atacar serviços que nem existem é perda de tempo e gera ruído desnecessário (logs, alertas).

2. Credenciais fracas/padrão ainda são a porta de entrada mais comum
O msfadmin:msfadmin aparecer tão facilmente no FTP mostra, na prática, por que "trocar a senha padrão" é o primeiro item de qualquer checklist de hardening. Isso vale tanto para sistemas quanto para IoT, roteadores, bancos de dados etc.

3. Nem toda automação funciona — e isso também é informação valiosa
No DVWA, se o token CSRF bloqueou o Medusa, você aprendeu que uma mitigação específica (proteção contra automação de formulário) estava funcionando. Saber documentar uma falha do ataque como um achado positivo de segurança é uma habilidade real de pentest — relatório não é só "o que quebrou", é também "o que resistiu e por quê".

4. Enumeração anônima pode vazar muito mais do que senhas
No SMB, mesmo sem nenhuma senha certa, você já conseguiu uma lista inteira de contas do sistema. Isso ensina que "vulnerabilidade" não é só "consegui logar" — é qualquer exposição de informação que ajude um atacante a planejar o próximo passo (nesse caso, saber quais usuários atacar).

5. A escolha da técnica de ataque importa
A diferença entre "muitas senhas em um usuário" (brute-force clássico, gera bloqueio) e "uma senha em muitos usuários" (password spraying, evita bloqueio) é uma lição real de como atacantes modernos evitam detecção. Isso também te ensina, do lado defensivo, por que bloqueio por tentativa não é suficiente sozinho — é preciso monitorar padrões de spraying também.

6. Metodologia > ferramenta
No fim, o valor do laboratório não é "saber rodar Medusa" — é internalizar o fluxo: reconhecer → testar hipóteses → validar manualmente → documentar comportamento (sucesso ou falha) → tirar conclusão de risco. Essa estrutura se repete em qualquer pentest real, trocando só as ferramentas._

## 🎓 Material de estudo (simulação)

Enquanto o laboratório com as VMs não é executado, a pasta
[`estudo/`](estudo/) traz uma aula guiada e uma simulação local em Python
(sem rede) da lógica da força bruta, comparando o cenário sem bloqueio com
o cenário com bloqueio após 3 falhas. É material de aprendizado, **não**
evidência dos testes nas VMs.

## 📁 Estrutura do repositório

```
.
├── README.md
├── wordlists/     # usuários e senhas do laboratório
├── scripts/       # comandos organizados por cenário
├── docs/          # roteiro de execução e checklist de evidências
├── estudo/        # aula guiada e simulação local (material de estudo)
└── images/        # capturas de tela dos testes
```

## 🔗 Referências

- Kali Linux — https://www.kali.org
- Medusa — https://github.com/jmk-foofus/medusa
- DVWA — https://github.com/digininja/DVWA
- Nmap — https://nmap.org
