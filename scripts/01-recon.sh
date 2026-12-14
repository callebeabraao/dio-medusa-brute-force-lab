#!/usr/bin/env bash
# Reconhecimento do alvo DO LABORATÓRIO (rede host-only)
# Uso: TARGET=192.168.56.101 ./scripts/01-recon.sh
set -euo pipefail
: "${TARGET:?Defina TARGET com o IP do Metasploitable 2}"
nmap -sV -p 21,80,139,445 "$TARGET"
