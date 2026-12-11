# -*- coding: utf-8 -*-
import json,os,html
H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(H,'roster.json'),encoding='utf-8'))
e=html.escape
PUB=lambda k:'同期' if k=='確認待ち' else k
SYM={'同期':'🚩 同期','サポーター':'🤝 サポーター','先輩':'🌟 先輩・応援'}
cnt={k:sum(1 for r in d['people'] if PUB(r['kubun'])==k) for k in['同期','サポーター','先輩']}
cards=''
for r in d['people']:
    chk=f'<div class="chk adm">管理用メモ(本当の区分: {r["kubun"]}): {e(r["check"])}</div>' if r['check'] else ''
    gen=''.join(f'<span class="g">{e(g)}</span>' for g in r['gen_names'])
    rd=''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">読んでほしい記事 ↗</a> ' for u in r['read_urls'])
    cards+=f'''<div class="card" data-k="{PUB(r['kubun'])}" data-s="{e((r['name']+r['comment']).lower())}">
<img src="{e(r['icon'])}" loading="lazy" alt=""><div class="b"><div class="top"><a class="n" href="{e(r['profile'])}" target="_blank" rel="noopener">{e(r['name'])}</a><span class="t t{['同期','サポーター','先輩'].index(PUB(r['kubun']))}">{SYM[PUB(r['kubun'])]}</span></div>
<div class="m">note歴 <b class="mo" data-d="{e(r['first_note'] or '')}">?</b>　記事数: {r['note_count'] if r['note_count'] is not None else '?'}</div>
<div>{gen}</div><div>{rd}</div>{chk}</div></div>'''
gen=''.join(f'<span class="chip">{e(g)} <i>{n}票</i></span>' for g,n in d['gen'])
hosts_html=''.join(f'<div class="hostcard"><img src="{e(h["icon"])}" alt=""><div class="hb"><a class="hn" href="{e(h["profile"])}" target="_blank" rel="noopener">{e(h["name"])}さん</a><span class="ht">🚩 企画の主催</span><div class="m">note歴 <b class="mo" data-d="{e(h.get("first_note") or "")}">?</b>　記事数: {h.get("note_count") if h.get("note_count") is not None else "?"}</div><a class="ha" href="{e(h["article"])}" target="_blank" rel="noopener">企画の記事 ↗</a></div></div>' for h in d.get('host_people',[]))
host_css='<style>.hostrow{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 12px;padding:10px 12px;border:2px solid #e8b53a;border-radius:16px;background:rgba(255,248,222,.92)}.hosttitle{font-weight:700;color:#8a5a00;width:100%}.hostcard{display:flex;align-items:center;gap:10px;flex:1 1 240px;background:#fff;border-radius:14px;padding:8px 12px;box-shadow:0 1px 4px rgba(120,80,0,.18)}.hostcard img{width:52px;height:52px;border-radius:50%;object-fit:cover;border:2px solid #e8b53a}.hb{display:flex;flex-direction:column;gap:2px}.hn{font-weight:700;color:#1f3350;text-decoration:none}.ht{font-size:12px;color:#8a5a00}.ha{font-size:12px;color:#1f78c8}</style>'
def li(f):
    return f'<li><img src="{e(f["icon"])}" alt=""><div><a href="{e(f["url"])}" target="_blank" rel="noopener">{e(f["title"])}</a><span>{e(f["author"])}　{e(f["at"])}</span></div></li>'
fl=''.join(li(f) for f in d['flags'] if f['kind']=='flag')
rl=''.join(li(f) for f in d['flags'] if f['kind']=='read')
page=f'''<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>黄金世代 同期名簿</title>
<meta property="og:type" content="website"><meta property="og:title" content="【完全自動更新】黄金世代 同期名簿">
<meta property="og:description" content="2026年下半期組＝黄金世代。同期・サポーター・先輩のみんなが見つかる名簿です(10分おきに自動更新)">
<meta property="og:image" content="https://yumenomirai00-collab.github.io/dokisei-roster/ogp.png?v=1"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="【完全自動更新】黄金世代 同期名簿"><meta name="twitter:image" content="https://yumenomirai00-collab.github.io/dokisei-roster/ogp.png?v=1"><style>
body{{background:#dff1ff url(bg.jpg) center top/cover fixed no-repeat}}#veil{{position:absolute;left:0;top:0;width:100%;z-index:-1;pointer-events:none;background:linear-gradient(rgba(238,248,255,.94) 0,rgba(238,248,255,.9) 420px,rgba(232,246,255,.74) 720px,rgba(246,251,255,.86));-webkit-mask-image:linear-gradient(#000 calc(100% - 45vh),transparent);mask-image:linear-gradient(#000 calc(100% - 45vh),transparent)}}.reveal{{height:105vh}}
body{{font-family:system-ui,"Yu Gothic",sans-serif;color:#1f3350;padding:16px;max-width:980px;margin:auto}}
h2,.sub,.bar,ul,h1{{text-shadow:0 0 6px #fff,0 0 3px #fff}}
h1{{font-size:clamp(26px,5.2vw,38px);line-height:1.25;margin:4px 0 8px;font-weight:800;color:#1f3350;text-shadow:0 0 8px #fff,0 0 4px #fff,2px 2px 0 #fff,-2px -2px 0 #fff,2px -2px 0 #fff,-2px 2px 0 #fff}}.l1{{display:inline-block;white-space:nowrap;font-size:clamp(15px,3.6vw,26px)}}.big{{font-size:clamp(46px,10vw,72px);letter-spacing:.06em;background:linear-gradient(135deg,#e8a317,#e8884a 45%,#9a63d6);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 0 3px #fff) drop-shadow(0 0 3px #fff) drop-shadow(0 2px 2px rgba(255,255,255,.9))}}h2{{font-size:17px;margin:28px 0 8px;border-left:5px solid #3b9be0;padding-left:8px}}
.sub{{color:#4a6685;font-size:13px}}.bar{{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}}
button{{border:1px solid #9cc8ee;background:#fff;border-radius:20px;padding:6px 14px;cursor:pointer;font-size:14px}}button.on{{background:#3b9be0;color:#fff;border-color:#3b9be0}}
input{{border:1px solid #9cc8ee;border-radius:20px;padding:6px 14px;font-size:14px;flex:1;min-width:140px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:10px}}
.card{{--c1:#f2c14e;--c2:#e8884a;display:flex;gap:12px;position:relative;border:2px solid transparent;border-radius:16px;padding:12px;background:linear-gradient(#ffffff,#f4faff) padding-box,linear-gradient(135deg,var(--c1),var(--c2)) border-box;box-shadow:0 3px 10px rgba(30,80,140,.16);transition:transform .15s,box-shadow .15s}}
.card:hover{{transform:translateY(-3px);box-shadow:0 8px 18px rgba(30,80,140,.26)}}
.card[data-k="サポーター"]{{--c1:#6cc5ae;--c2:#4a9fc4;background:linear-gradient(#fbfffd,#eef9f6) padding-box,linear-gradient(135deg,var(--c1),var(--c2)) border-box}}
.card[data-k="先輩"]{{--c1:#b7a6e8;--c2:#e89ac7;background:linear-gradient(#fdfbff,#f4effc) padding-box,linear-gradient(135deg,var(--c1),var(--c2)) border-box}}
.card::after{{content:'';position:absolute;right:10px;bottom:6px;width:34px;height:34px;opacity:.12;background:radial-gradient(circle at 30% 30%,var(--c1),transparent 70%)}}
.card img{{width:56px;height:56px;border-radius:50%;object-fit:cover;flex:none;border:3px solid #fff;box-shadow:0 0 0 2px var(--c1),0 2px 6px rgba(0,0,0,.15);background:#fff}}
.b{{min-width:0;flex:1}}.top{{display:flex;justify-content:space-between;gap:6px;align-items:start}}.n{{font-weight:600;color:#1f3350;text-decoration:none;font-size:14px;word-break:break-all}}
.t{{font-size:11px;border-radius:10px;padding:2px 8px;white-space:nowrap;color:#fff}}.t0{{background:linear-gradient(135deg,#f2b134,#e8884a)}}.t1{{background:linear-gradient(135deg,#4fb59b,#4a9fc4)}}.t2{{background:linear-gradient(135deg,#a794e0,#e48fbe)}}.t3{{background:#d9534f}}
.m{{font-size:11px;color:#5a7490;margin:3px 0}}.g{{display:inline-block;background:rgba(214,236,255,.9);border-radius:10px;padding:1px 8px;font-size:12px;margin:2px 3px 2px 0}}
.card a{{font-size:12px;color:#1f78c8}}.chk{{font-size:11px;color:#c0392b;margin-top:3px}}.adm{{display:none}}body.admin .adm{{display:block}}
ul{{padding-left:18px}}li{{margin:5px 0;font-size:14px}}li span{{color:#5a7490;font-size:12px;margin-left:8px}}.fl{{padding:0;margin:0}}.fl li{{list-style:none;display:flex;gap:10px;align-items:center;padding:8px 0;border-bottom:1px solid #e1eef9}}.fl li:last-child{{border:0}}.fl li div{{display:flex;flex-direction:column;min-width:0}}.fl li span{{margin:2px 0 0}}.fl a{{font-size:14px;word-break:break-all}}.panel{{background:rgba(255,255,255,.93);border:1px solid #cfe3f6;border-radius:14px;padding:6px 16px 14px;margin:18px 0}}.panel h2{{margin-top:12px;text-shadow:none}}.panel .sub,.panel ul{{text-shadow:none}}.chip{{display:inline-block;background:#e3f1fd;border-radius:16px;padding:4px 12px;margin:3px 4px 3px 0;font-size:14px;font-weight:600}}.chip i{{font-style:normal;font-weight:400;font-size:12px;color:#5a7490;margin-left:4px}}.fl img{{width:26px;height:26px;border-radius:50%}}
.hd{{display:flex;gap:14px;align-items:center;justify-content:space-between;flex-wrap:wrap}}.hdl{{position:relative;overflow:hidden;flex:1;min-width:260px;border:2px solid transparent;border-radius:20px;padding:16px 24px 14px;background:linear-gradient(135deg,rgba(18,34,84,.93),rgba(64,36,124,.93)) padding-box,linear-gradient(135deg,#ffe9a0,#e8a317 40%,#fff1bf 60%,#d9921c) border-box;box-shadow:0 8px 24px rgba(20,30,90,.45),0 0 18px rgba(255,214,110,.35)}}
.hdl::before{{content:'';position:absolute;top:-40%;left:-20%;width:60%;height:200%;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.14) 50%,transparent 70%);transform:rotate(8deg);pointer-events:none}}
.hdl::after{{content:'✦';position:absolute;right:16px;top:8px;font-size:22px;color:#ffe9a0;text-shadow:0 0 8px #ffd86b}}
.hdl h1{{margin:0 0 4px;color:#fff;text-shadow:0 2px 6px rgba(0,0,20,.55)}}
.hdl .l1{{letter-spacing:.06em;color:#fff;border-bottom:2px solid;border-image:linear-gradient(90deg,#ffe9a0,transparent) 1;padding-bottom:4px;margin-bottom:2px}}
.hdl .big{{background:linear-gradient(180deg,#fff3c4 0%,#ffd45e 45%,#e8962a 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 2px 0 rgba(90,40,0,.55)) drop-shadow(0 0 10px rgba(255,200,80,.55));letter-spacing:.1em}}
.hdl .sub{{color:#d5e3ff;text-shadow:none;margin-top:6px;position:relative}}
.hdl h1 .sub{{color:#ffe9a0;border:1px solid #ffe9a0;border-radius:10px;padding:0 8px;font-size:12px;vertical-align:middle;margin-left:6px;text-shadow:none}}.hdr{{flex:none;width:min(450px,100%);text-align:center}}.hdr img{{width:100%;max-height:340px;object-fit:contain;filter:drop-shadow(0 3px 6px rgba(20,60,110,.3))}}.hdr.empty img{{display:none}}.credit{{font-size:12px;line-height:1.6;color:#1f3350;background:rgba(255,255,255,.85);border-radius:12px;padding:6px 12px;display:inline-block;margin-top:4px}}.credit a{{color:#1f78c8}}.hdl{{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;overflow:visible!important}}.hdl{{position:relative}}.hdl::after{{display:none!important}}.hdl::before{{content:''!important;display:block!important;position:absolute;inset:-30px -50px -20px -50px;z-index:-1;background:radial-gradient(ellipse at 50% 45%,rgba(255,255,255,.95) 0,rgba(255,255,255,.88) 45%,rgba(255,255,255,0) 78%);transform:none!important;width:auto!important;height:auto!important;pointer-events:none}}.logo{{display:block;width:100%;max-width:560px;filter:drop-shadow(0 4px 8px rgba(20,50,110,.35))}}.pill{{display:inline-block;background:rgba(255,255,255,.88);border-radius:14px;padding:4px 12px;color:#35506e!important;margin-top:8px}}</style><div id="veil"></div><header class="hd"><div class="hdl"><h1><img class="logo" src="logo.png" alt="2026年下半期組 同期名簿"></h1><div class="sub pill">まこさん・わかモンさんの2つの記事のコメントから自動で作成 / 更新: {d['built']} / コメント{d['total_comments']}件</div></div><div class="hdr"><img src="cheer.png" alt="かなえとチャミが、わかモンさんとまこさんを応援しています" onerror="this.parentNode.classList.add('empty')"></div></header>
{host_css}<div class="hostrow"><div class="hosttitle">🚩 企画のおふたり</div>{hosts_html}</div>
<div class="bar"><button class="on" data-f="all">ぜんぶ {len(d['people'])}</button><button data-f="同期">🚩 同期 {cnt['同期']}</button><button data-f="サポーター">🤝 サポーター {cnt['サポーター']}</button><button data-f="先輩">🌟 先輩・応援 {cnt['先輩']}</button><input id="q" placeholder="名前・コメントで探す"></div>
<div class="grid" id="g">{cards}</div>
<div class="panel"><h2>世代名の案</h2><div>{gen}</div></div>
<div class="panel"><h2>旗を掲げた記事(#黄金世代 ほか)</h2><p class="sub">企画の記事: <a href="https://note.com/koakumako/n/n8f01a3b3e5e1" target="_blank" rel="noopener">こあく まこさん</a> / <a href="https://note.com/wakamon_manga/n/nfc674e88b20f" target="_blank" rel="noopener">わかモンさん</a>(以下は、参加した人の記事)</p><ul class="fl">{fl}</ul></div>
<div class="panel"><h2>同期に読んでほしい記事</h2><ul class="fl">{rl}</ul></div>
<p class="sub panel" style="padding:10px 16px">同期は2026年7月以降にnoteを始めた仲間、サポーターと先輩は応援してくれる仲間です。載せたくない方は、すぐ外せます。</p>
<div class="reveal"></div>
<script>
document.querySelectorAll('.mo').forEach(x=>{{const d=x.dataset.d;if(!d)return;const a=new Date(d),n=new Date();let m=(n.getFullYear()-a.getFullYear())*12+n.getMonth()-a.getMonth();if(n.getDate()<a.getDate())m--;x.textContent=m<1?'1ヵ月未満':(m+'ヵ月');x.title='最初の記事: '+d}});
if(location.search.includes('admin=1'))document.body.classList.add('admin');
let f='all';const g=document.getElementById('g'),q=document.getElementById('q');
function ap(){{const s=q.value.toLowerCase();g.querySelectorAll('.card').forEach(c=>{{c.style.display=((f=='all'||c.dataset.k==f)&&(!s||c.dataset.s.includes(s)))?'':'none'}})}}
document.querySelectorAll('button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('button').forEach(x=>x.classList.remove('on'));b.classList.add('on');f=b.dataset.f;ap()}});q.oninput=ap;
function veil(){{const v=document.getElementById('veil');v.style.height=Math.max(0,document.documentElement.scrollHeight-window.innerHeight*0.62)+'px'}}
window.addEventListener('load',veil);window.addEventListener('resize',veil);new ResizeObserver(veil).observe(document.body);
</script></html>'''
open(os.path.join(H,'index.html'),'w',encoding='utf-8').write(page)
print('ok')

