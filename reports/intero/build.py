import json, html
import sys
D=json.load(open(sys.argv[1])); P=D['li_periods']
e=html.escape
def money(x,dec=0): return '—' if x is None else f"${x:,.{dec}f}"
def n(x): return f"{x:,}"
def pct(x): return '—' if x is None else f"{x*100:.0f}%"
def trunc(s,k): return s if len(s)<=k else s[:k-1].rstrip()+'…'
reps=D['reps']; cold=sum(r['interested']+r['maybe'] for r in reps)
li=P['this']; lip=P['prior']; total=cold+li['leads']; totalp=D['prior_cold']+lip['leads']
spent=P['mtd']['spend']; remaining=D['budget_month']-spent
emailed=sum(r['emailed'] for r in reps)
# chart
weeks=[w[0] for w in D['cold_trend']]
cv=[w[1] for w in D['cold_trend']]; lv=[P[k]['leads'] for k in D['li_trend_weeks']]
W,H,top,bot,left=780,128,18,20,34; ymax=40
bw=70; gap=(W-left-len(weeks)*bw)/len(weeks)
svg=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
for t in range(0,ymax+1,10):
    y=top+(H-top-bot)*(1-t/ymax)
    svg.append(f'<line x1="{left}" x2="{W}" y1="{y}" y2="{y}" stroke="#e6e9ef"/><text x="{left-8}" y="{y+4}" text-anchor="end" class="ax">{t}</text>')
for i,(wk,c,l) in enumerate(zip(weeks,cv,lv)):
    x=left+gap/2+i*(bw+gap); last=i==len(weeks)-1
    ph=H-top-bot; hc=ph*c/ymax; hl=ph*l/ymax; y0=H-bot
    cc='#2a9d8f' if last else '#a8d8d1'; lc='#3a78c9' if last else '#a3bfe6'
    svg.append(f'<rect x="{x}" y="{y0-hc}" width="{bw}" height="{hc}" fill="{cc}"/>')
    svg.append(f'<rect x="{x}" y="{y0-hc-hl}" width="{bw}" height="{hl}" fill="{lc}"/>')
    svg.append(f'<text x="{x+bw/2}" y="{y0-hc-hl-6}" text-anchor="middle" class="bl">{c+l}</text>')
    svg.append(f'<text x="{x+bw/2}" y="{H-6}" text-anchor="middle" class="ax">{wk}</text>')
svg.append('</svg>'); svg=''.join(svg)
maxr=max(r['interested']+r['maybe'] for r in reps)
repbars=''.join(f'<div class="hb"><span class="hl">{e(r["name"])}</span><span class="bar" style="width:{95*(r["interested"]+r["maybe"])/maxr:.0f}px;background:#2a9d8f"></span><b>{r["interested"]+r["maybe"]}</b></div>' for r in reps)
def prow(lbl,p): return f'<tr><td>{lbl}</td><td>{money(p["spend"])}</td><td>{n(p["sends"])}</td><td>{pct(p["open_rate"])}</td><td>{p["clicks"]}</td><td>{p["leads"]}</td><td>{money(p["cpl"])}</td></tr>'
coldrows=''.join(f'<tr><td>{e(r[0][5:].replace("-","/"))}</td><td>{e(r[1])}</td><td>{e(trunc(r[3],34))}</td><td>{e(trunc(r[2],26))}</td><td class="em">{e(r[7] if len(r)>7 else "")}</td><td>{e(r[4])}</td><td class="q">“{e(trunc(r[6],110))}”</td></tr>' for r in D['cold_leads'])
lirows=''.join(f'<tr><td>{e(r[0][5:].replace("-","/"))}</td><td>{e(r[1]+" "+r[2])}</td><td>{e(r[3])}</td><td>{e(r[4])}</td><td class="em">{e(r[5])}</td><td>{e(r[7])}</td></tr>' for r in D['li_leads'])
best=''.join(f'<tr><td>{e(r["short"])}</td><td class="L">{e(r["best"])}</td><td>{n(r["delivered"])}</td><td>{r["replies"]}</td><td>{r["rate"]}</td></tr>' for r in reps)
reptab=''.join(f'<tr><td>{e(r["name"])}</td><td>{r["interested"]}</td><td>{r["maybe"]}</td><td>{r["interested"]+r["maybe"]}</td><td>{n(r["emailed"])}</td></tr>' for r in reps)
reptab+=f'<tr class="tot"><td>Total</td><td>{sum(r["interested"] for r in reps)}</td><td>{sum(r["maybe"] for r in reps)}</td><td>{cold}</td><td>{n(emailed)}</td></tr>'
period=D['period']
notes=''.join(f'<li>{e(x)}</li>' for x in D.get('li_notes',[]))
spent_label=D.get('spent_label','Spent this month')
H_=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Serif:wght@500&display=swap" rel="stylesheet">
<style>
@page{{size:Letter;margin:0.45in 0.5in}}
body{{font-family:'IBM Plex Sans',sans-serif;color:#1f2a3c;font-size:10.5px;margin:0}}
h1{{font-family:'IBM Plex Serif',serif;font-weight:500;font-size:27px;margin:0;color:#14213d}}
.hdr{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #1e3a5f;padding-bottom:6px;margin-bottom:12px}}
.sub{{font-size:11px;color:#333}} .rt{{text-align:right;font-size:11px;color:#555}} .rt b{{color:#444}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:10px}}
.k{{border:1px solid #d8dde6;border-radius:6px;padding:7px 12px;background:#f6f8fb}}
.k.dark{{background:#1e3a5f;color:#fff;border-color:#1e3a5f}} .k .l{{font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:#56627a}}
.k.dark .l,.k.dark .p{{color:#c9d5e6}} .k .v{{font-family:'IBM Plex Serif',serif;font-size:24px;margin:0}} .k .p{{font-size:10px;color:#56627a}}
.card{{border:1px solid #d8dde6;border-radius:6px;padding:8px 12px;margin-bottom:8px}}
.ct{{font-size:9.5px;letter-spacing:.06em;text-transform:uppercase;color:#56627a;margin-bottom:6px}}
.leg span{{display:inline-block;width:9px;height:9px;margin:0 4px 0 10px;vertical-align:-1px}}
.ax{{font-size:9.5px;fill:#56627a}} .bl{{font-size:10.5px;font-weight:600;fill:#1f2a3c}}
h2{{font-size:13.5px;font-weight:600;color:#1e3a5f;margin:6px 0 5px}} h2 i{{display:inline-block;width:10px;height:10px;margin-right:7px;vertical-align:0}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:10px}} .two .card{{margin-bottom:0}}
table{{width:100%;border-collapse:collapse}} td,th{{padding:3px 5px;border-bottom:1px solid #e6e9ef;text-align:left;vertical-align:top}}
th{{font-weight:400;color:#56627a;font-size:9.5px;border-bottom:1px solid #b9c1cf}}
.num td:not(:first-child),.num th:not(:first-child){{text-align:right}}
.num td.L,.num th.L{{text-align:left}} .kv td:last-child{{text-align:right}} .tot td{{font-weight:600}}
.hb{{display:flex;align-items:center;margin:9px 0}} .hl{{width:118px}} .bar{{height:13px;border-radius:2px;margin-right:7px}} .mut{{color:#56627a}}
.notes li{{margin:3px 0}} .notes ul{{margin:4px 0 0 16px;padding:0}}
.foot{{font-size:9px;color:#56627a;margin-top:4px}}
.pb{{page-break-before:always}} .q{{font-style:italic}} .leads td{{font-size:9.5px}} .em{{word-break:break-all}}
</style></head><body>
<div class="hdr"><div><h1>Intero weekly lead report</h1><div class="sub">Cold email + LinkedIn InMail ads</div></div><div class="rt"><b>{period}</b><br>Prepared by Veth Group</div></div>
<div class="kpis">
<div class="k dark"><div class="l">Positive replies this week</div><div class="v">{total}</div><div class="p">prior week {totalp}</div></div>
<div class="k"><div class="l">Cold email</div><div class="v">{cold}</div><div class="p">prior week {D["prior_cold"]}</div></div>
<div class="k"><div class="l">LinkedIn ad leads</div><div class="v">{li["leads"]}</div><div class="p">prior week {lip["leads"]}</div></div>
<div class="k"><div class="l">Cost per LinkedIn lead</div><div class="v">{money(li["cpl"])}</div><div class="p">prior week {money(lip["cpl"])}</div></div>
</div>
<div class="card"><div class="ct">Positive replies and leads per week, last 4 weeks</div>
<div class="leg"><span style="background:#2a9d8f;margin-left:0"></span>Cold email<span style="background:#3a78c9"></span>LinkedIn ads</div>{svg}</div>
<h2><i style="background:#3a78c9"></i>LinkedIn InMail ads</h2>
<div class="two">
<div class="card"><div class="ct">{e(D.get('budget_title','Monthly budget'))}</div>
<table class="kv"><tr><td>Monthly budget</td><td>{money(D["budget_month"])}</td></tr><tr><td>{spent_label}</td><td>{money(spent,2)}</td></tr><tr><td><b>Remaining this month</b></td><td><b>{money(remaining,2)}</b></td></tr><tr><td>Meetings booked</td><td>Tracked in your HubSpot</td></tr><tr><td>Cost per booked meeting</td><td>Pending meeting count</td></tr></table></div>
<div class="card"><div class="ct">This week at a glance</div>
<table class="kv"><tr><td>Spend</td><td>{money(li["spend"],2)}</td></tr><tr><td>InMails sent</td><td>{n(li["sends"])}</td></tr><tr><td>Opened</td><td>{n(li["opens"])} ({pct(li["open_rate"])})</td></tr><tr><td>Responses (button clicks)</td><td>{li["clicks"]} ({li["clicks"]/li["opens"]*100:.1f}% of opens)</td></tr><tr><td>Leads (forms submitted)</td><td>{li["leads"]}</td></tr></table></div>
</div>
<div class="card" style="margin-top:8px"><table class="num"><tr><th>Period</th><th>Spend</th><th>Sends</th><th>Open rate</th><th>Responses</th><th>Leads</th><th>Cost per lead</th></tr>
{prow("This week",li)}{prow("Prior week",lip)}{prow(D.get('mtd_label','Month to date'),P["mtd"])}{prow("Last 30 days",P["l30"])}</table>
<div class="notes"><ul>{notes}</ul></div></div>
<h2><i style="background:#2a9d8f"></i>Cold email</h2>
<div class="two">
<div class="card"><div class="ct">Positive replies by rep this week</div>{repbars}</div>
<div class="card"><div class="ct">This week at a glance</div><table class="num"><tr><th>Rep</th><th>Interested</th><th>Maybe later</th><th>Total</th><th>New prospects emailed</th></tr>{reptab}</table></div>
</div>
<div class="card" style="margin-top:8px"><div class="ct">Best message in running campaigns</div><table class="num"><tr><th>Rep</th><th class="L">Subject line</th><th>Delivered</th><th>Replies</th><th>Reply rate</th></tr>{best}</table></div>
<div class="foot">LinkedIn numbers are LinkedIn's own reporting; "responses" are InMail button clicks. Email replies exclude auto-replies. Meetings are booked through your HubSpot link, which LinkedIn can't see.</div>
<div class="pb"></div>
<div class="hdr"><div><h1>This week's leads</h1><div class="sub">Everyone who replied positively or submitted the LinkedIn form this week</div></div><div class="rt"><b>{period}</b></div></div>
<h2><i style="background:#3a78c9"></i>LinkedIn InMail ads · {li["leads"]} leads</h2>
<table class="leads"><tr><th style="width:6%">Date</th><th>Name</th><th>Title</th><th>Company</th><th>Email</th><th>Campaign</th></tr>{lirows}</table>
<h2><i style="background:#2a9d8f"></i>Cold email · {cold} positive replies</h2>
<table class="leads"><tr><th style="width:6%">Date</th><th style="width:12%">Name</th><th style="width:15%">Title</th><th style="width:12%">Company</th><th style="width:17%">Email</th><th style="width:7%">Rep</th><th>What they said</th></tr>{coldrows}</table>
</body></html>'''
open(sys.argv[2],'w').write(H_)
