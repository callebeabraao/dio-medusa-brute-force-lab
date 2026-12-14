# Aula guiada — antes das VMs

> Material de estudo. As saídas aqui são **simuladas/ilustrativas** e não
> substituem as evidências reais dos testes nas VMs para a entrega na DIO.

## Aula 1 — O conceito

Força bruta é testar credenciais de forma automatizada até acertar.
Três ingredientes decidem o sucesso:

1. **Wordlist** — a lista de usuários/senhas testados. Senha fora da lista = não encontra.
2. **Velocidade/paralelismo** — quantas tentativas por segundo o serviço aceita.
3. **Ausência de bloqueio** — sem lockout/rate limit, o atacante testa indefinidamente.

Rode a simulação local (sem rede) e observe os dois cenários:

```bash
python3 estudo/simulacao_local.py
```

- Sem bloqueio: `admin:password` é encontrado na 5ª tentativa.
- Com bloqueio após 3 falhas: nem a senha certa entra depois do bloqueio.

**Pergunta para refletir:** por que password spraying (1 senha x muitos
usuários) existe? Porque ele tenta ficar *abaixo* do limite de bloqueio de
cada conta.

## Aula 2 — Lendo um comando do Medusa

```bash
medusa -h $TARGET -U wordlists/users.txt -P wordlists/passwords.txt -M ftp -t 4 -f
```

- `-h` alvo · `-U` usuários · `-P` senhas · `-M` módulo (serviço)
- `-t 4` quatro tentativas em paralelo · `-f` para no primeiro sucesso
- Saída de sucesso costuma trazer `ACCOUNT FOUND` com usuário e senha.

## Aula 3 — Quando você puder instalar (roteiro)

1. Instale o VirtualBox: https://www.virtualbox.org
2. Kali Linux (imagem para VirtualBox): https://www.kali.org/get-kali/
   - Importe a imagem, 2 GB+ de RAM, rede Host-Only.
3. Metasploitable 2 (~800 MB): https://sourceforge.net/projects/metasploitable/
   - Descompacte, crie VM Linux/Ubuntu 32-bit com 512 MB–1 GB,
     use o disco existente `Metasploitable.vmdk`, rede **Host-Only**.
   - Login da VM: `msfadmin` / `msfadmin` (só para ver o IP com `ifconfig`).
4. No Kali: `ping <IP-do-alvo>` e depois siga `docs/roteiro-execucao.md`.

⚠️ O Metasploitable é propositalmente vulnerável: nunca ligue essa VM em
rede com internet ou na sua rede doméstica. Host-Only sempre.

## Depois da execução real

Me envie os prints e resultados de cada cenário que eu atualizo o README
do GitHub com as evidências verdadeiras e deixo o texto de entrega pronto.
