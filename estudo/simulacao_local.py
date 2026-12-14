#!/usr/bin/env python3
"""
SIMULACAO LOCAL (sem rede, sem VMs) da logica de um ataque de forca bruta.
Objetivo: entender o conceito antes de usar Kali + Medusa no laboratorio.
Nenhum sistema real e acessado: o "servico" e apenas uma funcao Python.
"""

# "Servico" ficticio: usuario -> senha (fraca, de proposito)
SERVICO = {"msfadmin": "msfadmin", "admin": "password"}

USUARIOS = ["admin", "user", "msfadmin"]
SENHAS = ["123456", "letmein", "qwerty", "admin", "password", "msfadmin"]


def tentar_login(usuario, senha, tentativas, bloqueio_apos=None):
    """Retorna True se acertou. Simula bloqueio apos N falhas."""
    if bloqueio_apos and tentativas.get(usuario, 0) >= bloqueio_apos:
        return False  # conta bloqueada: nem a senha certa entra
    if SERVICO.get(usuario) == senha:
        return True
    tentativas[usuario] = tentativas.get(usuario, 0) + 1
    return False


def forca_bruta(bloqueio_apos=None):
    tentativas = {}
    total = 0
    print(f"\n=== Forca bruta {'COM bloqueio apos '+str(bloqueio_apos)+' falhas' if bloqueio_apos else 'SEM bloqueio'} ===")
    for usuario in USUARIOS:
        for senha in SENHAS:
            total += 1
            ok = tentar_login(usuario, senha, tentativas, bloqueio_apos)
            print(f"[{total:02d}] {usuario}:{senha} -> {'SUCESSO' if ok else 'falha'}")
            if ok:
                print(f"--> Credencial encontrada: {usuario}:{senha} em {total} tentativas")
                return usuario, senha, total
    print("--> Nenhuma credencial encontrada (a wordlist nao continha a senha, ou houve bloqueio)")
    return None


if __name__ == "__main__":
    forca_bruta()                 # cenario vulneravel: sem limite de tentativas
    forca_bruta(bloqueio_apos=3)  # cenario mitigado: lockout
    print("\nLicao: senha fraca + sem bloqueio = acesso. Bloqueio + senha forte = ataque inviavel.")
