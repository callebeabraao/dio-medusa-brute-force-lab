# Roteiro de execução (passo a passo)

## 1. Montar o laboratório
- [ ] Instalar VirtualBox
- [ ] Criar/importar VM Kali Linux
- [ ] Criar/importar VM Metasploitable 2
- [ ] Configurar as duas VMs em rede **Host-Only** (mesma rede)
- [ ] Anotar os IPs (`ip a` no Kali; no Metasploitable, login e `ifconfig`)
- [ ] Testar conectividade: `ping <IP-do-alvo>` a partir do Kali

## 2. Reconhecimento
- [ ] `export TARGET=<IP-do-Metasploitable>`
- [ ] `./scripts/01-recon.sh` e salvar print em `images/02-nmap.png`

## 3. Cenário FTP
- [ ] `./scripts/02-ftp-medusa.sh`
- [ ] Validar o login encontrado com um cliente FTP
- [ ] Print em `images/03-medusa-ftp.png`

## 4. Cenário DVWA
- [ ] Abrir `http://$TARGET/dvwa` no navegador do Kali e conhecer o login
- [ ] Inspecionar os campos do formulário (nomes dos inputs)
- [ ] Ajustar e rodar `./scripts/03-dvwa-medusa.sh`
- [ ] Print em `images/04-dvwa.png` (incluindo eventual bloqueio por token)

## 5. Cenário SMB
- [ ] `./scripts/04-smb-spraying.sh`
- [ ] Print em `images/05-smb.png`

## 6. Documentar e publicar
- [ ] Preencher os campos "preencher" do README com os SEUS resultados
- [ ] Escrever a seção "O que aprendi"
- [ ] Criar repositório público no GitHub e subir os arquivos
- [ ] Entregar o link na DIO com uma breve descrição
