# SABO GUARD v7.0 - SOC Enterprise

Sistema de Monitoramento e Segurança Corporativo com LGPD, Threat Score e Isolamento de Rede

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![SOC](https://img.shields.io/badge/SOC-Enterprise-red)

## 🚀 Funcionalidades V7.0

- **Threat Score 0-100**: Avalia risco de cada usuário/IP em tempo real
- **Honeypot Inteligente**: Isca que detecta atacantes e gera alerta crítico
- **Isolamento de Rede**: Bloqueia IP suspeito automaticamente via iptables
- **Relatórios PDF LGPD**: Geração automática com `gera_pdf.sh`
- **Painel HTML**: Dashboard em `painel.html` com status da SOC
- **Detecção**: Port Scan, DDoS, Brute Force, SQL Injection

## 📦 Arquivos

| Arquivo | Função |
| --- | --- |
| `sabo_guard_v7.py` | Core do sistema SOC |
| `gera_pdf.sh` | Gera relatório PDF LGPD |
| `painel.html` | Dashboard Web da SOC |
| `demo.txt` | demostração demo. (Não usar em produção.)|

## ⚡ Como Usar

```bash
python3 sabo_guard_v7.py
bash gera_pdf.sh
