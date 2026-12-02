import math, sys
LANG='pt'
T={ 'pt':dict(
  run='ativo',wed='qua',dc=',',d2='dados',sh='Partilha',hc='Homelab Control',ok='Tudo em ordem',upd='atualizado há 12 s',mem='Memória',load='Carga',disks='Discos',bk='Backups',ct='Contentores',
  fc='previsão: cheio daqui a 9 meses',ago='há',ret='réplica externa',cert='Certificados TLS',valid='válido ainda 58 dias',upds='Atualizações pendentes',n3='3 de segurança',net='Ligação',lat='latência 14 ms',
  op='Painel de operação',today='Hoje · registo intradiário',svc='Serviço',proj='Projeção do fim do dia',alert='Alertas',a1='Serviço B abaixo da meta há 40 min',a2='Tendência descendente no Serviço C',
  imp='Importação de relatório',diff='Pré-visualização das diferenças',month='Relatório mensal',ready='pronto',
  ind='Indicador de serviço',now='agora',lw='mesmo dia da semana anterior',today2='hoje',below='Abaixo do limiar às 11:30',meta='meta'),
 'en':dict(
  run='running',wed='Wed',dc='.',d2='data',sh='Share',hc='Homelab Control',ok='All good',upd='updated 12 s ago',mem='Memory',load='Load',disks='Disks',bk='Backups',ct='Containers',
  fc='forecast: full in 9 months',ago='',ret='off-site replica',cert='TLS certificates',valid='valid for 58 more days',upds='Pending updates',n3='3 security',net='Connection',lat='latency 14 ms',
  op='Operations dashboard',today='Today · intraday log',svc='Service',proj='End-of-day projection',alert='Alerts',a1='Service B below target for 40 min',a2='Downward trend on Service C',
  imp='Report import',diff='Preview of differences',month='Monthly report',ready='ready',
  ind='Service indicator',now='now',lw='same weekday last week',today2='today',below='Below threshold at 11:30',meta='target')}
CSS='''*{box-sizing:border-box;margin:0}body{background:#11111b;color:#cdd6f4;font:15px/1.4 "Inter","Ubuntu","Segoe UI",system-ui,sans-serif;width:var(--w,1256px);padding:28px}
.top{display:flex;align-items:center;gap:14px;margin-bottom:20px}h1{font-size:22px}.pill{background:#1f3a2c;color:#a6e3a1;border-radius:99px;padding:4px 14px;font-size:13px}.mut{color:#7f849c;font-size:13px}
.g{display:grid;gap:16px}.c{background:#1e1e2e;border:1px solid #313244;border-radius:12px;padding:16px 18px}.c h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#a6adc8;margin-bottom:10px}
.big{font-size:30px;font-weight:600}.bar{height:8px;background:#313244;border-radius:9px;overflow:hidden;margin:6px 0 2px}.bar i{display:block;height:100%;background:#89b4fa}
.row{display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid #2a2b3c;font-size:14px}.row:last-child{border:0}.ok{color:#a6e3a1}.warn{color:#f9e2af}.bad{color:#f38ba8}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#a6e3a1;margin-right:8px}'''
NOTA={'pt':'Imagem ilustrativa, com dados inventados: o aspeto real pode ser diferente.','en':'Illustrative image with invented data: the real appearance may differ.'}
def page(body,h=760,w=1256):
    foot='' if w==560 else f'<div class=mut style="margin-top:18px;font-size:12px">{NOTA[LANG]}</div>'
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--w:{w}px">{body}{foot}'

def hc(t):
    disks=[('/',38),(t['d2'],64),('backups',71)]
    d=''.join(f'<div class=row><span>{n}</span><span>{p} %</span></div><div class=bar><i style="width:{p}%"></i></div>' for n,p in disks)
    bks=[(t['sh'],6,'ok'),('Paperless',5,'ok'),('Nextcloud',4,'ok'),(t['ret'],9,'ok')]
    b=''.join(f'<div class=row><span><span class=dot></span>{n}</span><span class=mut>{t["ago"]+" " if t["ago"] else ""}{h} h{" ago" if not t["ago"] else ""}</span></div>' for n,h,_ in bks)
    cs=['Nextcloud','Paperless-ngx','FreshRSS','Uptime Kuma','Netdata','Traefik']
    c=''.join(f'<div class=row><span><span class=dot></span>{n}</span><span class=ok>{t['run']}</span></div>' for n in cs)
    return page(f'''<div class=top><h1>{t['hc']}</h1><span class=pill>{t['ok']}</span><span class=mut>{t['upd']}</span></div>
<div class=g style="grid-template-columns:repeat(4,1fr)">
<div class=c><h2>{t['mem']}</h2><div class=big>41 %</div><div class=bar><i style="width:41%"></i></div><div class=mut>1{t["dc"]}4 / 3{t["dc"]}3 GB</div></div>
<div class=c><h2>{t['load']}</h2><div class=big>0{t['dc']}32</div><div class=mut>1 / 5 / 15 min · 0{t['dc']}32 · 0{t['dc']}28 · 0{t['dc']}25</div></div>
<div class=c><h2>{t['cert']}</h2><div class="big ok">OK</div><div class=mut>{t['valid']}</div></div>
<div class=c><h2>{t['upds']}</h2><div class="big warn">7</div><div class=mut>{t['n3']}</div></div></div>
<div class=g style="grid-template-columns:1fr 1fr 1fr;margin-top:16px">
<div class=c><h2>{t['disks']}</h2>{d}<div class=mut style="margin-top:6px">{t['fc']}</div></div>
<div class=c><h2>{t['bk']}</h2>{b}</div>
<div class=c><h2>{t['ct']}</h2>{c}</div></div>''')
def poly(vals,w,h,mx,mn=0):
    n=len(vals);return ' '.join(f'{i*w/(n-1):.1f},{h-(v-mn)/(mx-mn)*h:.1f}' for i,v in enumerate(vals))
def op(t):
    xs=range(20)
    series=[('A','#89b4fa',[60+8*math.sin(i/3)+i*.6 for i in xs]),('B','#f9e2af',[55-i*.55+4*math.sin(i/2) for i in xs]),('C','#a6e3a1',[70+6*math.sin(i/4+1) for i in xs])]
    W,H=700,230
    lines=''.join(f'<polyline fill=none stroke="{c}" stroke-width=2.5 points="{poly(v,W,H,100,30)}"/>' for _,c,v in series)
    leg=''.join(f'<span style="color:{c};margin-right:18px">● {t["svc"]} {n}</span>' for n,c,_ in series)
    grid=''.join(f'<line x1=0 x2={W} y1={H*k/4} y2={H*k/4} stroke="#313244"/>' for k in range(5))
    kp=''.join(f'<div class=c><h2>{t["svc"]} {n}</h2><div class=big style="color:{c}">{v}</div><div class=mut>{t["proj"]}: {p}</div></div>' for n,c,v,p in [('A','#89b4fa','72','75'),('B','#f9e2af','48','46'),('C','#a6e3a1','71','70')])
    al=''.join(f'<div class=row><span class=warn>▲ {a}</span></div>' for a in (t['a1'],t['a2']))
    return page(f'''<div class=top><h1>{t['op']}</h1><span class=mut>{t['today']}</span></div>
<div class=g style="grid-template-columns:repeat(3,1fr)">{kp}</div>
<div class=g style="grid-template-columns:1.7fr 1fr;margin-top:16px"><div class=c><h2>{t['today']}</h2><div style="margin-bottom:8px">{leg}</div><svg width={W} height={H} style="overflow:visible">{grid}{lines}</svg></div>
<div class=g><div class=c><h2>{t['alert']}</h2>{al}</div><div class=c><h2>{t['imp']}</h2><div class=row><span>{t['diff']}</span><span class=ok>3 ✓</span></div><div class=row><span>{t['month']}</span><span class=ok>{t['ready']}</span></div></div></div></div>''')
def ind(t):
    xs=range(40)
    lw=[78+10*math.sin(i/6)+i*.15 for i in xs]
    cur=[78+9*math.sin(i/6)+i*.12-(max(0,i-27)*1.6) for i in xs][:30]
    W,H=520,200
    grid=''.join(f'<line x1=0 x2={W} y1={H*k/4} y2={H*k/4} stroke="#313244"/>' for k in range(5))
    thr=f'<line x1=0 x2={W} y1={H*0.55} y2={H*0.55} stroke="#f38ba8" stroke-dasharray="6 5"/><text x=4 y={H*0.55-6} fill="#f38ba8" font-size=12>{t["meta"]}</text>'
    pc=' '.join(f'{i*W/39:.1f},{H-(v-50)/50*H:.1f}' for i,v in enumerate(cur))
    pl=poly(lw,W,H,100,50)
    return page(f'''<div style="background:#000;margin:-28px -28px 0;padding:6px 18px;display:flex;justify-content:space-between;font-size:14px"><span>Activities</span><span>{t['wed']} 11:42</span><span><b style="color:#f9e2af">▼ 71{t['dc']}4 %</b> &nbsp;−2{t['dc']}1</span></div>
<div style="margin:18px 0 0 0;width:600px" class=c><h2>{t['ind']}</h2><div style="display:flex;gap:14px;align-items:baseline"><span class=big>71{t['dc']}4 %</span><span class=bad>▼ 2{t['dc']}1</span><span class=mut>{t['now']}</span></div>
<div style="margin:12px 0 6px;font-size:13px"><span style="color:#89b4fa">━ {t['today2']}</span> &nbsp; <span style="color:#6c7086">╌ {t['lw']}</span></div>
<svg width={W} height={H} style="overflow:visible">{grid}{thr}<polyline fill=none stroke="#6c7086" stroke-dasharray="5 4" stroke-width=2 points="{pl}"/><polyline fill=none stroke="#89b4fa" stroke-width=2.5 points="{pc}"/></svg>
<div class=row style="margin-top:12px"><span class=warn>⚠ {t['below']}</span></div></div>''',h=420,w=660)

S={'pt':dict(t='Monitor de SLA',sub='Indicadores de nível de serviço',last='Última extração',nxt='Próxima extração',ok='dados atualizados',svc='Serviço',val='SLA',st='Estado',hist='Histórico de cálculos',csv='Exportar resumo CSV',try_='Nova tentativa',okk='Cumprido',bad='Abaixo',dc=',',runs=['09:15 · concluída','09:30 · concluída','09:45 · 2.ª tentativa, concluída','10:00 · concluída']),
 'en':dict(t='SLA Monitor',sub='Service-level indicators',last='Last extraction',nxt='Next extraction',ok='data up to date',svc='Service',val='SLA',st='Status',hist='Calculation history',csv='Export summary as CSV',try_='Retry',okk='Met',bad='Below',dc='.',runs=['09:15 · completed','09:30 · completed','09:45 · 2nd attempt, completed','10:00 · completed'])}
def sla(t):
    s=S[LANG]; d=s['dc']
    rows=[('A',98.7,1),('B',96.2,1),('C',91.4,0),('D',99.1,1),('E',97.5,1)]
    tr=''.join(f'<div class=row style="display:grid;grid-template-columns:1fr 90px 100px;text-align:right"><span style="text-align:left">{s["svc"]} {n}</span><span>{str(v).replace(".",d)} %</span><span class={"ok" if g else "warn"}>{s["okk"] if g else s["bad"]}</span></div>' for n,v,g in rows)
    rn=''.join(f'<div class=row><span class=mut>{r}</span></div>' for r in s['runs'])
    return page(f'''<div class=top><h1>{s['t']}</h1><span class=pill>{s['ok']}</span><span class=mut>{s['last']} 10:00 · {s['nxt']} 10:15</span></div>
<div class=g style="grid-template-columns:1.6fr 1fr"><div class=c><h2>{s['sub']}</h2><div class=row style="display:grid;grid-template-columns:1fr 90px 100px;text-align:right;color:#7f849c;font-size:12px"><span style="text-align:left">{s['svc']}</span><span>{s['val']}</span><span>{s['st']}</span></div>{tr}</div>
<div class=c><h2>{s['hist']}</h2>{rn}<div class=row><span class=ok>⬇ {s['csv']}</span></div></div></div>''')
LANG='pt'

# Versões compactas (560 px de largura) para as miniaturas dos cartões: o texto fica legível quando a imagem é reduzida
def tsla(t):
    s=S[LANG]; d=s['dc']; g='display:grid;grid-template-columns:1fr 90px 100px;text-align:right'
    tr=''.join(f'<div class=row style="{g}"><span style="text-align:left">{s["svc"]} {n}</span><span>{str(v).replace(".",d)} %</span><span class={"ok" if o else "warn"}>{s["okk"] if o else s["bad"]}</span></div>' for n,v,o in [('A',98.7,1),('B',96.2,1),('C',91.4,0),('D',99.1,1)])
    return page(f'<div class=top style="margin-bottom:14px"><h1>{s["t"]}</h1><span class=pill>{s["ok"]}</span></div><div class=c><h2>{s["sub"]}</h2><div class=row style="{g};color:#7f849c;font-size:12px"><span style="text-align:left">{s["svc"]}</span><span>{s["val"]}</span><span>{s["st"]}</span></div>{tr}</div>',w=560)
def top(t):
    xs=range(20); W,H=460,170
    series=[('A','#89b4fa',[60+8*math.sin(i/3)+i*.6 for i in xs]),('B','#f9e2af',[55-i*.55+4*math.sin(i/2) for i in xs]),('C','#a6e3a1',[70+6*math.sin(i/4+1) for i in xs])]
    lines=''.join(f'<polyline fill=none stroke="{c}" stroke-width=2.5 points="{poly(v,W,H,100,30)}"/>' for _,c,v in series)
    leg=''.join(f'<span style="color:{c};margin-right:16px">● {t["svc"]} {n}</span>' for n,c,_ in series)
    grid=''.join(f'<line x1=0 x2={W} y1={H*k/4} y2={H*k/4} stroke="#313244"/>' for k in range(5))
    return page(f'<div class=top style="margin-bottom:14px"><h1>{t["op"]}</h1></div><div class=c><h2>{t["today"]}</h2><div style="margin-bottom:8px">{leg}</div><svg width={W} height={H} style="overflow:visible">{grid}{lines}</svg></div>',w=560)
def thc(t):
    bks=[(t['sh'],6),('Paperless',5),(t['ret'],9)]
    b=''.join(f'<div class=row><span><span class=dot></span>{n}</span><span class=mut>{(t["ago"]+" ") if t["ago"] else ""}{h} h{"" if t["ago"] else " ago"}</span></div>' for n,h in bks[:2])
    return page(f"""<div class=top style="margin-bottom:12px"><h1>{t['hc']}</h1><span class=pill>{t['ok']}</span></div>
<div class=g style="grid-template-columns:repeat(3,1fr);gap:12px"><div class=c style="padding:14px"><h2>{t['mem']}</h2><div class=big>41 %</div><div class=bar><i style="width:41%"></i></div></div>
<div class=c style="padding:14px"><h2>{t['load']}</h2><div class=big>0{t['dc']}32</div></div><div class=c style="padding:14px"><h2>TLS</h2><div class="big ok">OK</div></div></div>
<div class=c style="margin-top:12px"><h2>{t['bk']}</h2>{b}</div>""",w=560)

# Inbox Assistant e Radar X (dados inventados: remetentes, temas e textos genéricos)
X={'pt':dict(ia='Inbox Assistant',ia_ok='triagem concluída',ia_last='Última triagem 10:05',sub='Mensagens classificadas',snd='Remetente',cat='Categoria',act='Ação',
  rows=[('Remetente A','Fatura','Enviada para o arquivo'),('Remetente B','Newsletter','Arquivada'),('Remetente C','Pessoal','Mantida na caixa'),('Remetente D','Fatura','Enviada para o arquivo'),('Remetente E','Aviso','Mantida na caixa'),('Remetente F','Newsletter','Arquivada')],
  sum='Resumo diário',sumrows=[('Mensagens lidas','24'),('Anexos arquivados','3'),('Repetidas ignoradas','0'),('Classificadas por regras','21'),('Classificadas por LLM','3')],tg='enviado no Telegram às 18:00',
  rx='Radar X',trend='Temas em tendência',tr=[('Tema 1','12 fontes'),('Tema 2','8 fontes'),('Tema 3','5 fontes')],draft='Rascunho',tone='tom: informativo',
  text='Resumo claro do tema, em português europeu, com os factos principais e sem sensacionalismo.',src='Fontes: Fonte 1 · Fonte 2 · Fonte 3',conf='Confirmar e agendar',note='nada é publicado sem a tua confirmação',net='X · Threads'),
 'en':dict(ia='Inbox Assistant',ia_ok='triage complete',ia_last='Last triage 10:05',sub='Classified messages',snd='Sender',cat='Category',act='Action',
  rows=[('Sender A','Invoice','Sent to the archive'),('Sender B','Newsletter','Archived'),('Sender C','Personal','Kept in inbox'),('Sender D','Invoice','Sent to the archive'),('Sender E','Notice','Kept in inbox'),('Sender F','Newsletter','Archived')],
  sum='Daily summary',sumrows=[('Messages read','24'),('Attachments archived','3'),('Duplicates skipped','0'),('Classified by rules','21'),('Classified by LLM','3')],tg='sent on Telegram at 18:00',
  rx='Radar X',trend='Trending topics',tr=[('Topic 1','12 sources'),('Topic 2','8 sources'),('Topic 3','5 sources')],draft='Draft',tone='tone: informative',
  text='A clear summary of the topic, with the main facts and no sensationalism.',src='Sources: Source 1 · Source 2 · Source 3',conf='Confirm and schedule',note='nothing is published without your confirmation',net='X · Threads')}
CATC={'Fatura':'ok','Invoice':'ok','Newsletter':'mut','Pessoal':'warn','Personal':'warn','Aviso':'warn','Notice':'warn'}
GR='display:grid;grid-template-columns:1fr 110px 190px;text-align:left'
def iarows(s,n):
    return ''.join(f'<div class=row style="{GR}"><span>{a}</span><span class={CATC[b]}>{b}</span><span class=mut>{c}</span></div>' for a,b,c in s['rows'][:n])
def inbox(t):
    s=X[LANG]
    sm=''.join(f'<div class=row><span>{a}</span><span>{b}</span></div>' for a,b in s['sumrows'])
    return page(f'<div class=top><h1>{s["ia"]}</h1><span class=pill>{s["ia_ok"]}</span><span class=mut>{s["ia_last"]}</span></div><div class=g style="grid-template-columns:1.7fr 1fr"><div class=c><h2>{s["sub"]}</h2><div class=row style="{GR};color:#7f849c;font-size:12px"><span>{s["snd"]}</span><span>{s["cat"]}</span><span>{s["act"]}</span></div>{iarows(s,6)}</div><div class=c><h2>{s["sum"]}</h2>{sm}<div class=mut style="margin-top:8px">{s["tg"]}</div></div></div>')
def tinbox(t):
    s=X[LANG]; g='display:grid;grid-template-columns:1fr 96px 150px'
    r=''.join(f'<div class=row style="{g}"><span>{a}</span><span class={CATC[b]}>{b}</span><span class=mut>{c}</span></div>' for a,b,c in s['rows'][:4])
    return page(f'<div class=top style="margin-bottom:14px"><h1>{s["ia"]}</h1><span class=pill>{s["ia_ok"]}</span></div><div class=c><h2>{s["sub"]}</h2><div class=row style="{g};color:#7f849c;font-size:12px"><span>{s["snd"]}</span><span>{s["cat"]}</span><span>{s["act"]}</span></div>{r}</div>',w=560)
BTN='display:inline-block;background:#89b4fa;color:#11111b;border-radius:8px;padding:7px 14px;font-weight:600;font-size:14px'
def radar(t):
    s=X[LANG]
    tr=''.join(f'<div class=row><span>{a}</span><span class=mut>{b}</span></div>' for a,b in s['tr'])
    return page(f'<div class=top><h1>{s["rx"]}</h1><span class=mut>{s["net"]}</span></div><div class=g style="grid-template-columns:1fr 1.4fr"><div class=c><h2>{s["trend"]}</h2>{tr}</div><div class=c><h2>{s["draft"]} · {s["tone"]}</h2><div style="font-size:16px;line-height:1.5;margin-bottom:10px">{s["text"]}</div><div class=mut>{s["src"]}</div><div style="margin-top:14px"><span style="{BTN}">{s["conf"]}</span> &nbsp;<span class=mut>{s["note"]}</span></div></div></div>')
def tradar(t):
    s=X[LANG]
    return page(f'<div class=top style="margin-bottom:14px"><h1>{s["rx"]}</h1><span class=mut>{s["net"]}</span></div><div class=c><h2>{s["draft"]} · {s["tone"]}</h2><div style="font-size:16px;line-height:1.5;margin-bottom:10px">{s["text"]}</div><div class=mut>{s["src"]}</div><div style="margin-top:14px"><span style="{BTN}">{s["conf"]}</span></div><div class=mut style="margin-top:8px;font-size:12px">{s["note"]}</div></div>',w=560)

# buffer-cli: terminal com dados inventados
B={'pt':dict(cmd='buffer --via x,threads --in 2h "Texto de exemplo."',pv='pré-visualização',x='X',th='Threads',chars='caracteres',lim='limite',dup='duplicados: nenhum',ok='agendada para hoje às 14:30',ch='2 redes · 1 imagem',cmd2='buffer --ficheiro lote.csv --simular',out2='12 publicações · 0 duplicadas · nada enviado'),
 'en':dict(cmd='buffer --via x,threads --in 2h "Example text."',pv='preview',x='X',th='Threads',chars='characters',lim='limit',dup='duplicates: none',ok='scheduled for today at 14:30',ch='2 networks · 1 image',cmd2='buffer --file batch.csv --dry-run',out2='12 posts · 0 duplicates · nothing sent')}
TERM='background:#1e1e2e;border:1px solid #313244;border-radius:12px;padding:18px 20px;font:15px/1.7 monospace'
def bterm(b,full):
    b=B[LANG]; pr='<span style="color:#89b4fa">~ $</span>'
    lines=f'<div>{pr} {b["cmd"]}</div><div style="color:#7f849c;margin-top:6px">{b["pv"]} · {b["ch"]}</div>'
    lines+=f'<div>  <span style="color:#a6e3a1">✓</span> {b["x"]:8}  {17 if LANG=='pt' else 13} / 280 {b["chars"]}</div><div>  <span style="color:#a6e3a1">✓</span> {b["th"]:8}  {17 if LANG=='pt' else 13} / 500 {b["chars"]}</div><div style="color:#7f849c">  {b["dup"]}</div><div style="margin-top:6px"><span style="color:#a6e3a1">✓ {b["ok"]}</span></div>'
    lines+=f'<div style="margin-top:12px">{pr} {b["cmd2"]}</div><div style="color:#7f849c">  {b["out2"]}</div>'
    if full: lines+=f'<div style="margin-top:10px">{pr} <span style="background:#a6e3a1;color:#1e1e2e">&nbsp;</span></div>'
    return lines
def buffercli(t): return page(f'<div style="{TERM}">{bterm(None,True)}</div>',w=900)
def tbuffercli(t): return page(f'<div style="{TERM};font-size:12.5px;white-space:nowrap;overflow:hidden">{bterm(None,False)}</div>',w=560)

# Servidor doméstico e Automação do servidor (dados inventados)
V={'pt':dict(hs='Servidor doméstico',hs_ok='tudo a correr',svc='Serviços',name='Serviço',stack='Função',st='Estado',up='ativo',
  rows=[('Nextcloud','ficheiros'),('Paperless-ngx','documentos'),('FreshRSS','notícias'),('Uptime Kuma','disponibilidade'),('Netdata','métricas')],
  dep='Deploy contínuo',steps=[('push','ramo principal'),('CI','validação'),('deploy','servidor')],depok='último deploy concluído',
  au='Automação do servidor',au_ok='backups verificados',bk='Backups de hoje',job='Tarefa',when='Hora',res='Resultado',
  jobs=[('Partilha','18:00','Verificado'),('Paperless','19:30','Verificado'),('Nextcloud','20:00','Verificado'),('Réplica externa','—','Cifrada')],
  nxt='Próximo ciclo',sched='agendado',down='Encerramento depois dos backups',wake='Arranque automático no próximo dia útil'),
 'en':dict(hs='Home server',hs_ok='all running',svc='Services',name='Service',stack='Role',st='Status',up='running',
  rows=[('Nextcloud','files'),('Paperless-ngx','documents'),('FreshRSS','news'),('Uptime Kuma','availability'),('Netdata','metrics')],
  dep='Continuous deployment',steps=[('push','main branch'),('CI','validation'),('deploy','server')],depok='last deploy completed',
  au='Server automation',au_ok='backups verified',bk="Today's backups",job='Job',when='Time',res='Result',
  jobs=[('Share','18:00','Verified'),('Paperless','19:30','Verified'),('Nextcloud','20:00','Verified'),('Off-site replica','—','Encrypted')],
  nxt='Next cycle',sched='scheduled',down='Shutdown after the backups',wake='Automatic start on the next working day')}
GV='display:grid;grid-template-columns:1fr 130px 90px;text-align:right'
def svrows(v,n): return ''.join(f'<div class=row style="{GV}"><span style="text-align:left"><span class=dot></span>{a}</span><span class=mut>{b}</span><span class=ok>{v["up"]}</span></div>' for a,b in v['rows'][:n])
def sthead(v): return f'<div class=row style="{GV};color:#7f849c;font-size:12px"><span style="text-align:left">{v["name"]}</span><span>{v["stack"]}</span><span>{v["st"]}</span></div>'
def pipe(v): return ' <span class=mut>→</span> '.join(f'<span class=ok>✓ {a}</span> <span class=mut>({b})</span>' for a,b in v['steps'])
def servidor(t):
    v=V[LANG]
    return page(f'<div class=top><h1>{v["hs"]}</h1><span class=pill>{v["hs_ok"]}</span></div><div class=g style="grid-template-columns:1.6fr 1fr"><div class=c><h2>{v["svc"]}</h2>{sthead(v)}{svrows(v,5)}</div><div class=c><h2>{v["dep"]}</h2><div style="line-height:2">{pipe(v)}</div><div class=mut style="margin-top:10px">{v["depok"]}</div></div></div>')
def tservidor(t):
    v=V[LANG]
    return page(f'<div class=top style="margin-bottom:14px"><h1>{v["hs"]}</h1><span class=pill>{v["hs_ok"]}</span></div><div class=c><h2>{v["svc"]}</h2>{sthead(v)}{svrows(v,4)}</div>',w=560)
GA='display:grid;grid-template-columns:1fr 70px 110px;text-align:right'
def aurows(v,n): return ''.join(f'<div class=row style="{GA}"><span style="text-align:left"><span class=dot></span>{a}</span><span class=mut>{b}</span><span class=ok>{c}</span></div>' for a,b,c in v['jobs'][:n])
def auhead(v): return f'<div class=row style="{GA};color:#7f849c;font-size:12px"><span style="text-align:left">{v["job"]}</span><span>{v["when"]}</span><span>{v["res"]}</span></div>'
def automacao(t):
    v=V[LANG]
    return page(f'<div class=top><h1>{v["au"]}</h1><span class=pill>{v["au_ok"]}</span></div><div class=g style="grid-template-columns:1.6fr 1fr"><div class=c><h2>{v["bk"]}</h2>{auhead(v)}{aurows(v,4)}</div><div class=c><h2>{v["nxt"]}</h2><div class=row><span>{v["down"]}</span><span class=mut>{v["sched"]}</span></div><div class=row><span>{v["wake"]}</span><span class=mut>{v["sched"]}</span></div></div></div>')
def tautomacao(t):
    v=V[LANG]
    return page(f'<div class=top style="margin-bottom:14px"><h1>{v["au"]}</h1><span class=pill>{v["au_ok"]}</span></div><div class=c><h2>{v["bk"]}</h2>{auhead(v)}{aurows(v,4)}</div>',w=560)
for lang in ('pt','en'):
    LANG=lang
    t=T[lang]
    for name,f in (('t-servidor-domestico',tservidor),('servidor-domestico',servidor),('t-automacao-servidor',tautomacao),('automacao-servidor',automacao),('t-buffer-cli',tbuffercli),('buffer-cli',buffercli),('t-inbox-assistant',tinbox),('t-radar-x',tradar),('inbox-assistant',inbox),('radar-x',radar),('t-monitor-sla',tsla),('t-painel-operacao',top),('t-homelab-control',thc),('monitor-sla',sla),('homelab-control',hc),('painel-operacao',op),('indicador-servico',ind)):
        open(f'{name}-{lang}.html','w',encoding='utf-8').write(f(t))
