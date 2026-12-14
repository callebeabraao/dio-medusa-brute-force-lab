# Resumo dos 3 cenários

> Material de estudo baseado nas simulações locais da pasta `estudo/`.
> As evidências reais virão da execução nas VMs (Kali + Metasploitable 2).

| Cenário | Estratégia | Como o sucesso é reconhecido | Defesa que mais importa |
|---|---|---|---|
| FTP (porta 21) | Muitas senhas, poucos usuários | Código `230` (aceito) x `530` (negado) | SFTP/FTPS, sem anônimo, bloqueio, fail2ban |
| DVWA (web) | Automatizar o formulário de login | Ausência do texto de erro (`DENY-SIGNAL`) | Token anti-CSRF, rate limit, CAPTCHA, MFA |
| SMB (139/445) | 1 senha comum, muitos usuários (spraying) | Login aceito em alguma conta enumerada | Senhas únicas, sem SMBv1/sessão nula, monitoramento |

## A lição que liga os três

Força bruta não quebra criptografia: ela explora **senha fraca ou
reutilizada** combinada com **ausência de limite de tentativas**.
Cada cenário mostra uma camada da defesa:

1. **FTP** — sem bloqueio e em texto claro, a wordlist decide.
2. **DVWA** — o token anti-CSRF quebra a automação ingênua, mas não
   substitui bloqueio, CAPTCHA e MFA.
3. **SMB** — mesmo com bloqueio por conta, o spraying caça o elo fraco;
   a defesa é senha única por conta e detectar 1 origem x muitos usuários.

## Próximos passos (execução real)

1. Instalar VirtualBox, Kali e Metasploitable 2 em rede host-only.
2. Seguir `docs/roteiro-execucao.md` e o checklist de evidências.
3. Preencher os resultados no README e entregar o link na DIO.
