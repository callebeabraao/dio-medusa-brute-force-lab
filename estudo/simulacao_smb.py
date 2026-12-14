#!/usr/bin/env python3
"""
SIMULACAO LOCAL: forca bruta classica x password spraying (sem rede).
Regra do "servidor": conta bloqueia apos 3 falhas.
Material de estudo: nao e SMB real nem o Medusa.
"""
# Usuarios ficticios enumerados; um deles reutilizou uma senha comum.
CONTAS = {
    "admin":   "X9!forte-unica",
    "maria":   "Outra#Senha9",
    "joao":    "Unica$2026x",
    "service": "SenhaComum123",   # <-- o elo fraco
    "backup":  "BemForte!77",
    "suporte": "Troquei#ontem1",
}
BLOQUEIO_APOS = 3

def tentar(conta, senha, falhas):
    if falhas.get(conta, 0) >= BLOQUEIO_APOS:
        return "BLOQUEADA"
    if CONTAS.get(conta) == senha:
        return "SUCESSO"
    falhas[conta] = falhas.get(conta, 0) + 1
    return "falha"

print("=== 1) Forca bruta classica: muitas senhas em 1 usuario (admin) ===")
falhas = {}
for senha in ["123456", "password", "admin", "SenhaComum123", "X9!forte-unica"]:
    print(f"admin:{senha} -> {tentar('admin', senha, falhas)}")
print("--> A conta bloqueou antes de chegar na senha certa.\n")

print("=== 2) Password spraying: 1 senha comum em muitos usuarios ===")
falhas = {}
for conta in CONTAS:
    r = tentar(conta, "SenhaComum123", falhas)
    print(f"{conta}:SenhaComum123 -> {r}")
    if r == "SUCESSO":
        print(f"--> Acesso obtido: {conta} (1 tentativa por conta, nenhum bloqueio)")
        break
print("\nLicao: spraying explora senha reutilizada/comum ficando abaixo do bloqueio.")
print("Defesa: senhas unicas e fortes por conta + MFA + monitorar 1 origem x muitos usuarios.")
