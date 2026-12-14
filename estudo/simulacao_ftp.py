#!/usr/bin/env python3
"""
SIMULACAO LOCAL das respostas de um servidor FTP (sem rede).
Mostra o que o Medusa "enxerga" a cada tentativa: 530 = negado, 230 = aceito.
Nao e o Medusa nem um servidor real: e material de estudo.
"""
CREDENCIAIS = {"msfadmin": "msfadmin"}  # conta ficticia do laboratorio
USUARIOS = ["admin", "ftpuser", "msfadmin"]
SENHAS = ["123456", "password", "msfadmin"]

def resposta_ftp(usuario, senha):
    if CREDENCIAIS.get(usuario) == senha:
        return "230 Login successful."
    return "530 Login incorrect."

tentativa = 0
print("220 (simulacao) Servidor FTP pronto")
for usuario in USUARIOS:
    for senha in SENHAS:
        tentativa += 1
        r = resposta_ftp(usuario, senha)
        print(f"[{tentativa:02d}] USER {usuario} / PASS {senha} -> {r}")
        if r.startswith("230"):
            print(f"--> Acesso obtido: {usuario}:{senha} em {tentativa} tentativas")
            raise SystemExit
print("--> Nenhuma credencial da wordlist funcionou")
