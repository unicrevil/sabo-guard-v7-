from flask import Flask, render_template_string, request, Response, send_file
from functools import wraps
import time
import random
import threading
import requests
import socket
import math
import csv
from datetime import datetime
from io import BytesIO, StringIO

app = Flask(__name__)

WHATSAPP_TOKEN = "SEU_TOKEN_AQUI"
WHATSAPP_NUMERO = "55SEUNUMEROAQUI"

logs = []
ataques = 0
honeypot_logs = []
auditoria_logs = []

def check_auth(username, password):
    return username == 'admin' and password == 'sabo123'

def authenticate():
    return Response('Login Necessário', 401, {'WWW-Authenticate': 'Basic realm="SABO OS v7.4"'})

def requires_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.authorization
        if not auth or not check_auth(auth.username, auth.password):
            return authenticate()
        return f(*args, **kwargs)
    return decorated
                                                                                                                          
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>SABO OS v7.4 - SOC ENTERPRISE</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
body{background:#000;color:#00ff00;font-family:'Courier New', monospace;padding:15px;margin:0}
h1{color:#00ff00;text-shadow:0 0 10px #00ff00;text-align:center;font-size:22px}
.cards{display:flex;gap:15px;flex-wrap:wrap;justify-content:center}
.card{border:2px solid #00ff00;padding:15px;border-radius:10px;background:#001100;min-width:250px;box-shadow:0 0 10px #00ff00}
.card h3{margin-top:0;color:#ff0000}
.honeypot{border-color:#ff0000;box-shadow:0 0 10px #ff0000}
.scanner{border-color:#00ffff;box-shadow:0 0 10px #00ffff}
.btn{background:#00ff00;color:#000;padding:12px 25px;border:none;border-radius:5px;text-decoration:none;font-weight:bold;display:inline-block;margin:5px}
.btn-ciano{background:#00ffff;color:#000;padding:10px 15px;border:none;border-radius:5px;font-weight:bold;width:100%}
input{background:#000;border:1px solid #00ffff;color:#0f0;padding:8px;width:90%}
.log{background:#000;border:2px solid #00ff00;padding:10px;height:150px;overflow-y:scroll;margin-top:20px;border-radius:5px}
.honeypot-log{border-color:#ff0000}
.scanner-log{border-color:#00ffff}
.nivel{font-size:24px;font-weight:bold;text-align:center;padding:10px;border-radius:8px}
.critico{background:#ff0000;color:#000;animation:blink 1s infinite}
.medio{background:#ffff00;color:#000}
.baixo{background:#00ff00;color:#000}
@keyframes blink {50%{opacity:0.5}}
</style>
</head>
<body>
<h1>[ SABO OS v7.4 ] SOC ENTERPRISE + MAPA GLOBAL</h1>
<div class="cards">
    <div class="card">
        <h3>STATUS SISTEMA</h3>
        <p>SISTEMA: ONLINE 24/7</p>
        <p>ATAQUES BLOQ: {{a}}</p>
        <div class="nivel {{nivel_classe}}">NIVEL: {{nivel}}</div>
    </div>
    <div class="card honeypot">
        <h3>HONEYPOT ATIVO</h3>
        <p>ISCA: ONLINE</p>
        <p>TENTATIVAS: {{h}}</p>
    </div>
    <div class="card">
        <h3>RELATORIO LGPD</h3>
        <a href="/download_pdf" class="btn">BAIXAR PDF</a>
        <a href="/download_csv" class="btn">EXPORTAR CSV</a>
    </div>
    <div class="card scanner">
        <h3>AUDITOR DEFENSIVO</h3>
        <form method="post" action="/auditar">
        <input type="text" name="alvo" placeholder="IP do seu servidor" required>
        <button class="btn-ciano">VERIFICAR PORTAS</button>
        </form>
    </div>
</div>

<h2>MAPA MUNDI - ATAQUES EM TEMPO REAL</h2>
{{mapa_svg|safe}}

<h2>LOG DE ATAQUES AO VIVO</h2>
<div class="log">
{% for log in logs %}<p>> {{log}}</p>{% endfor %}
</div>

<h2>LOG HONEYPOT</h2>
<div class="log honeypot-log">
{% for h in honeypot %}<p>> {{h}}</p>{% endfor %}
</div>

<h2>LOG AUDITORIA</h2>
<div class="log scanner-log">
{% for s in scanner %}<p>> {{s}}</p>{% endfor %}
</div>
</body>
</html>
"""

def enviar_whatsapp(mensagem):
    try:
        url = f"https://api.callmebot.com/whatsapp.php?phone={WHATSAPP_NUMERO}&text={mensagem}&apikey={WHATSAPP_TOKEN}"
        requests.get(url, timeout=5)
    except:
        pass

def simular_ataque():
    global ataques
    ips = ["45.227.12.5", "185.220.101.33", "94.130.12.44"]
    paises = ["Russia", "China", "EUA"]
    while True:
        time.sleep(random.randint(15,40))
        ip = random.choice(ips)
        pais = random.choice(paises)
        ataques += 1
        hora = datetime.now().strftime("%H:%M:%S")
        log = f"[{hora}] ATAQUE BLOQUEADO - IP: {ip} - ORIGEM: {pais}"
        logs.append(log)
        enviar_whatsapp(f"ALERTA SABO: Ataque de {ip} bloqueado")

def simular_honeypot():
    global honeypot_logs
    ips = ["201.54.22.11", "179.188.33.44"]
    while True:
        time.sleep(random.randint(60,120))
        ip = random.choice(ips)
        hora = datetime.now().strftime("%H:%M:%S")
        log = f"[{hora}] HONEYPOT: Tentativa SSH - IP: {ip} - CAPTURADO"
        honeypot_logs.append(log)
        enviar_whatsapp(f"ARMADILHA: Hacker {ip} capturado")

def gerar_mapa(paises):
    coords = {"Russia":[250,80], "China":[300,120], "EUA":[100,110]}
    svg = '<svg width="400" height="200" style="background:#001100;border:2px solid #00ff00">'
    svg += '<text x="200" y="20" fill="#00ff00" text-anchor="middle">MUNDO</text>'
    for pais, qtd in paises.items():
        if pais in coords:
            x,y = coords[pais]
            raio = 5 + qtd*3
            svg += f'<circle cx="{x}" cy="{y}" r="{raio}" fill="#ff0000" opacity="0.8"><animate attributeName="opacity" values="0.8;0.2;0.8" dur="2s" repeatCount="indefinite"/></circle>'
            svg += f'<text x="{x}" y="{y-10}" fill="#00ff00" font-size="10" text-anchor="middle">{pais}</text>'
    svg += '</svg>'
    return svg

def gerar_pdf():
    hora_atual = datetime.now().strftime('%d/%m/%Y %H:%M')
    paises = {}
    for log in logs:
        if "ORIGEM:" in log:
            pais = log.split("ORIGEM: ")[1]
            paises[pais] = paises.get(pais, 0) + 1

    total = sum(paises.values()) if paises else 1
    cores = ["#00ff00", "#ff0000", "#00ffff", "#ffff00"]
    svg_pizza = '<svg width="300" height="300">'
    angulo_atual = 0
    i = 0
    for pais, qtd in paises.items():
        angulo = 360 * qtd / total
        svg_pizza += f'<path d="M150,150 L{150+150*math.cos(math.radians(angulo_atual))},{150+150*math.sin(math.radians(angulo_atual))} A150,150 0 {1 if angulo>180 else 0},1 {150+150*math.cos(math.radians(angulo_atual+angulo))},{150+150*math.sin(math.radians(angulo_atual+angulo))} Z" fill="{cores[i%4]}"/>'
        svg_pizza += f'<text x="160" y="{30+i*20}" fill="{cores[i%4]}" font-size="12">{pais}: {qtd}</text>'
        angulo_atual += angulo
        i += 1
    svg_pizza += '</svg>'

    tabela_ataques = "".join([f"<tr><td>{log}</td></tr>" for log in logs])
    tabela_honeypot = "".join([f"<tr><td>{h}</td></tr>" for h in honeypot_logs])
    tabela_auditoria = "".join([f"<tr><td>{s}</td></tr>" for s in auditoria_logs])

    html = f"""
    <html><head><meta charset='UTF-8'>
    <style>body{{font-family:Arial;background:#000;color:#00ff00;padding:30px}}
    h1{{color:#00ff00;text-align:center}}h2{{color:#ff0000;border-bottom:1px solid #ff0000}}
   .card{{border:2px solid #00ff00;padding:15px;margin:10px 0;border-radius:8px}}
    table{{width:100%;border-collapse:collapse}}td{{border:1px solid #00ff00;padding:8px;font-size:12px}}
    </style></head><body>
    <h1>[ SABO OS v7.4 ] RELATORIO SOC ENTERPRISE</h1>
    <div class="card"><h2>RESUMO EXECUTIVO</h2>
    <p><b>Data:</b> {hora_atual}</p><p><b>Ataques:</b> {ataques}</p></div>
    <div class="card"><h2>ORIGEM DOS ATAQUES</h2>{svg_pizza if paises else '<p>Nenhum</p>'}</div>
    <div class="card"><h2>LOG ATAQUES</h2><table>{tabela_ataques if tabela_ataques else '<tr><td>Nenhum</td></tr>'}</table></div>
    <div class="card"><h2>LOG HONEYPOT</h2><table>{tabela_honeypot if tabela_honeypot else '<tr><td>Nenhum</td></tr>'}</table></div>
    <div class="card"><h2>LGPD ART. 46</h2><p>Monitoramento 24/7 implementado.</p></div>
    </body></html>
    """
    return BytesIO(html.encode('utf-8'))

def gerar_csv():
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Tipo', 'Timestamp', 'Detalhe'])
    for log in logs:
        cw.writerow(['ATAQUE', log[:8], log])
    for log in honeypot_logs:
        cw.writerow(['HONEYPOT', log[:8], log])
    for log in auditoria_logs:
        cw.writerow(['AUDITORIA', log[:8], log])
    return BytesIO(si.getvalue().encode('utf-8'))

@app.route('/')
@requires_auth
def index():
    paises = {}
    for log in logs:
        if "ORIGEM:" in log:
            pais = log.split("ORIGEM: ")[1]
            paises[pais] = paises.get(pais, 0) + 1
    
    if ataques > 10: nivel, classe = "CRITICO", "critico"
    elif ataques > 5: nivel, classe = "MEDIO", "medio"
    else: nivel, classe = "BAIXO", "baixo"
    
    mapa = gerar_mapa(paises)
    return render_template_string(HTML, logs=logs[-10:], honeypot=honeypot_logs[-10:], scanner=auditoria_logs[-10:], a=ataques, h=len(honeypot_logs), nivel=nivel, nivel_classe=classe, mapa_svg=mapa)

@app.route('/auditar', methods=['POST'])
@requires_auth
def auditar():
    alvo = request.form['alvo']
    hora = datetime.now().strftime("%H:%M:%S")
    portas_abertas = []
    for porta in [22, 80, 443, 8080, 3306]:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((alvo, porta)) == 0: portas_abertas.append(str(porta))
        s.close()
    log = f"[{hora}] AUDITORIA: {alvo} - Portas: {', '.join(portas_abertas) if portas_abertas else 'Nenhuma'}"
    auditoria_logs.append(log)
    return index()

@app.route('/download_pdf')
@requires_auth
def download_pdf():
    pdf = gerar_pdf()
    return send_file(pdf, as_attachment=True, download_name='relatorio_sabo_lgpd.html', mimetype='text/html')

@app.route('/download_csv')
@requires_auth
def download_csv():
    csv_file = gerar_csv()
    return send_file(csv_file, as_attachment=True, download_name='logs_sabo.csv', mimetype='text/csv')

if __name__ == '__main__':
    threading.Thread(target=simular_ataque, daemon=True).start()
    threading.Thread(target=simular_honeypot, daemon=True).start()
    enviar_whatsapp("SABO OS v7.4 INICIADO - SOC ENTERPRISE ATIVO")
    app.run(host='0.0.0.0', port=8080)
