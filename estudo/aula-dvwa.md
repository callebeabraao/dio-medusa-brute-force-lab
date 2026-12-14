# Aula — Cenário Web (DVWA)

> Material de estudo. A saída abaixo é de uma **simulação local**
> (`simulacao_dvwa.py`), não de um teste real nas VMs.

## Como um login web funciona

1. O navegador faz **GET** na página e recebe o formulário HTML.
2. Ao enviar, faz **POST** com os campos (ex.: `username`, `password`, `Login`).
3. O servidor responde com uma página: erro (`Login failed`) ou sucesso
   (área logada) — e cria um cookie de sessão (`PHPSESSID`).

Diferente do FTP, não há código numérico simples: a ferramenta precisa
reconhecer o sucesso **pelo texto da página**. É o papel do
`DENY-SIGNAL` no módulo `web-form` do Medusa: se o texto de erro aparece,
a tentativa falhou.

## A defesa que o FTP não tem: token anti-CSRF

Versões do DVWA incluem um campo escondido `user_token` que muda a cada
acesso à página. Quem automatiza de forma ingênua, reutilizando o mesmo
token, é barrado mesmo com a senha certa:

```
=== Login SEM token anti-CSRF ===
[01] admin:123456 -> Login failed
[02] admin:letmein -> Login failed
[03] admin:qwerty -> Login failed
[04] admin:password -> Welcome to Damn Vulnerable Web Application!
--> Acesso obtido em 4 tentativas

=== Login COM token anti-CSRF ===
[01] admin:123456 -> Login failed (token invalido/expirado)
[02] admin:letmein -> Login failed (token invalido/expirado)
[03] admin:qwerty -> Login failed (token invalido/expirado)
[04] admin:password -> Login failed (token invalido/expirado)
--> Sem acesso: a automacao ingenua foi barrada

Licao: o token nao torna a senha forte, mas quebra a automacao simples.
Defesa completa = token + bloqueio/rate limit + CAPTCHA + MFA + senha forte.
```

Se isso acontecer no seu teste real, **documente**: é uma mitigação
funcionando. O desafio é flexível e valoriza a análise.

## Níveis de segurança do DVWA

O DVWA tem níveis *low, medium, high* e *impossible*. No nível baixo, as
proteções são mínimas; nos altos entram atrasos, tokens e bloqueios.
Comparar os níveis é uma ótima seção para o README.

## No laboratório real (quando as VMs estiverem prontas)

```bash
export TARGET=192.168.56.101
# No navegador do Kali: http://$TARGET/dvwa  (conhecer o formulario)
# Inspecionar os campos: nomes dos inputs username/password/Login
medusa -h $TARGET -u admin -P wordlists/passwords.txt -M web-form \
  -m FORM:"dvwa/login.php" \
  -m DENY-SIGNAL:"Login failed" \
  -m FORM-DATA:"post?username=&password=&Login=Login"
```

Evidências: print da tela de login, print da execução/resultado e print
da área logada (ou do bloqueio por token, se ocorrer).

## Mitigações para documentar

Token anti-CSRF, bloqueio e rate limiting por IP/conta, CAPTCHA, MFA,
mensagem de erro genérica (sem revelar se o usuário existe), senhas
fortes, cookies de sessão seguros (`HttpOnly`, `Secure`, `SameSite`) e
monitoramento de múltiplas falhas.

## Quiz rápido

1. Para que serve o `DENY-SIGNAL` no Medusa?
2. Por que um token que muda a cada acesso quebra a automação simples?
3. Token anti-CSRF sozinho impede força bruta? O que mais é necessário?
