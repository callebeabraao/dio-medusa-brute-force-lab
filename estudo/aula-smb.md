# Aula — Cenário SMB (enumeração + password spraying)

> Material de estudo. A saída abaixo é de uma **simulação local**
> (`simulacao_smb.py`), não de um teste real nas VMs.

## O que é o SMB

SMB é o protocolo de compartilhamento de arquivos/impressoras do mundo
Windows (portas **139/445**). No Metasploitable 2 ele roda uma versão
antiga (Samba), historicamente permissiva.

## Etapa 1 — Enumeração

Antes de tentar senhas, descobre-se **quem existe** e **o que está
compartilhado**. Configurações antigas permitiam sessão nula/anônima
listando usuários e compartilhamentos:

```bash
nmap --script smb-enum-users,smb-enum-shares -p 445 $TARGET
enum4linux -U $TARGET        # alternativa
```

Enumeração bem-sucedida já é um achado: ela entrega a lista de alvos.

## Etapa 2 — Password spraying

Com bloqueio após poucas falhas, força bruta clássica (muitas senhas em
1 usuário) trava a conta. O spraying inverte: **1 senha comum em muitos
usuários**, 1 tentativa por conta, abaixo do limite de bloqueio.

```
=== 1) Forca bruta classica: muitas senhas em 1 usuario (admin) ===
admin:123456 -> falha
admin:password -> falha
admin:admin -> falha
admin:SenhaComum123 -> BLOQUEADA
admin:X9!forte-unica -> BLOQUEADA
--> A conta bloqueou antes de chegar na senha certa.

=== 2) Password spraying: 1 senha comum em muitos usuarios ===
admin:SenhaComum123 -> falha
maria:SenhaComum123 -> falha
joao:SenhaComum123 -> falha
service:SenhaComum123 -> SUCESSO
--> Acesso obtido: service (1 tentativa por conta, nenhum bloqueio)

Licao: spraying explora senha reutilizada/comum ficando abaixo do bloqueio.
Defesa: senhas unicas e fortes por conta + MFA + monitorar 1 origem x muitos usuarios.
```

No Medusa, repare a troca: `-U` recebe a lista de usuários e `-p`
(minúsculo) recebe **uma** senha:

```bash
medusa -h $TARGET -U wordlists/users.txt -p 'SenhaComum123' -M smbnt -t 2
```

## Como isso é detectado (visão do defensor)

Nos logs, spraying tem assinatura clara: **uma origem** tentando login
em **muitos usuários diferentes** em pouco tempo, quase sempre falhando.
Alertar nesse padrão vale mais que contar falhas de uma conta só.

## Mitigações para documentar

Desativar **SMBv1**, restringir sessões nulas/anônimas, senhas fortes e
**únicas por conta** (spraying vive de senha reutilizada), MFA onde
aplicável, bloqueio inteligente, segmentação/firewall (SMB não deve ser
exposto fora da rede interna) e monitoramento dos logs.

## Quiz rápido

1. Qual a diferença entre força bruta clássica e password spraying?
2. Por que enumerar usuários antes muda a qualidade do ataque?
3. Que padrão nos logs denuncia um spraying?
