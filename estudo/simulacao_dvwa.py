#!/usr/bin/env python3
"""
SIMULACAO LOCAL de um login web tipo DVWA (sem rede, sem navegador).
Compara: formulario SEM token anti-CSRF x COM token que muda a cada acesso.
Material de estudo: nao e o DVWA real nem o Medusa.
"""
import secrets

USUARIO, SENHA_CERTA = "admin", "password"
SENHAS = ["123456", "letmein", "qwerty", "password"]

class Formulario:
    """Imita a pagina de login: cada GET gera um token novo (se ativado)."""
    def __init__(self, com_token):
        self.com_token = com_token
        self.token_atual = None
    def abrir_pagina(self):
        self.token_atual = secrets.token_hex(4) if self.com_token else None
        return self.token_atual
    def enviar(self, usuario, senha, token):
        if self.com_token and token != self.token_atual:
            return "Login failed (token invalido/expirado)"
        if usuario == USUARIO and senha == SENHA_CERTA:
            return "Welcome to Damn Vulnerable Web Application!"
        return "Login failed"

def ataque_ingenuo(com_token):
    """Atacante simples: le o formulario uma vez e repete o mesmo token."""
    form = Formulario(com_token)
    token_capturado = form.abrir_pagina()   # le uma unica vez
    print(f"\n=== Login {'COM' if com_token else 'SEM'} token anti-CSRF ===")
    for i, senha in enumerate(SENHAS, 1):
        if com_token:
            form.abrir_pagina()  # cada nova visita invalida o token antigo
        r = form.enviar(USUARIO, senha, token_capturado)
        print(f"[{i:02d}] {USUARIO}:{senha} -> {r}")
        if r.startswith("Welcome"):
            print(f"--> Acesso obtido em {i} tentativas")
            return
    print("--> Sem acesso: a automacao ingenua foi barrada")

ataque_ingenuo(com_token=False)
ataque_ingenuo(com_token=True)
print("\nLicao: o token nao torna a senha forte, mas quebra a automacao simples.")
print("Defesa completa = token + bloqueio/rate limit + CAPTCHA + MFA + senha forte.")
