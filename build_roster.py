# -*- coding: utf-8 -*-
"""同期名簿(黄金世代)ビルダー  - note の公開コメントだけを読む。投稿・ログインはしない。
使い方: python -I build_roster.py   → roster.json と index.html を作る
手直し: overrides.json に {"urlname":{"区分":"同期|サポーター|先輩","載せない":true}} を書く
"""
import json,re,time,math,os,sys,urllib.request,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__))
HOSTS={'koakumako':'n8f01a3b3e5e1','wakamon_manga':'nfc674e88b20f'}
ARTICLES=list(HOSTS.values())
CUTOFF='2026-07-01'   # この日以降に始めた人=同期
TAGS=['黄金世代','2026年下半期','同期','世代']
UA={'User-Agent':'Mozilla/5.0'}
def get(u):
    for i in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except Exception as e:
            time.sleep(1.5)
    return None
def txt(n):
    if n.get('type')=='text':return n['value']
    s=''.join(txt(c) for c in n.get('children',[]))
    return s+('\n' if n.get('tag_name') in('p','br') else '')
cache_p=os.path.join(HERE,'cache_users.json')
cache=json.load(open(cache_p,encoding='utf-8')) if os.path.exists(cache_p) else {}
def first_note(u):
    if u in cache and cache[u].get('first'):return cache[u]
    d=get(f"https://note.com/api/v2/creators/{u}/contents?kind=note&page=1")
    time.sleep(.25)
    if not d:return {'first':None,'count':None}
    d=d['data'];n=d['totalCount'];per=max(len(d['contents']),1)
    lp=max(1,math.ceil(n/per))
    last=d['contents'] if lp==1 else (get(f"https://note.com/api/v2/creators/{u}/contents?kind=note&page={lp}") or {'data':{'contents':[]}})['data']['contents']
    dates=[c['publishAt'][:10] for c in last if c.get('publishAt')]
    r={'first':min(dates) if dates else None,'count':n}
    cache[u]=r;time.sleep(.25);return r
# 1) コメント収集
comments=[]
for k in ARTICLES:
    p=1
    while p<30:
        d=get(f"https://note.com/api/v3/notes/{k}/note_comments?page={p}")
        if not d or not d['data']:break
        for c in d['data']:
            comments.append({'art':k,'user':c['user'],'text':txt(c['comment']).strip(),'at':c['created_at']})
        if not d.get('next_page'):break
        p+=1;time.sleep(.25)
# 2) 人ごとにまとめる
people={}
NEG=re.compile(r'(同期じゃない|同期ではない|同期じゃなく|ギリ同期|ギリギリ|同期にはなれ|先輩|上半期|1期先輩|2周年|初投稿調べたら|あと1か月遅く)')
SUP=re.compile(r'(サポーター|応援(させ|してます|してる))')
YES=re.compile(r'(同期(です|だ|宣言|認定|ですね|になります|よろしく)|同期とさせ|同期の仲間|同期でした|同期だよ|同期って)')
URL=re.compile(r'https?://note\.com/[A-Za-z0-9_\-]+/n/[a-z0-9]+')
NAME=re.compile(r'([^\s　、。,.「」『』()（）①②③:：]{1,12}世代)')
for c in comments:
    u=c['user']['urlname']
    if u in HOSTS:continue
    pp=people.setdefault(u,{'urlname':u,'nickname':c['user']['nickname'],'icon':c['user']['profile_image_url'],'texts':[],'when':c['at']})
    pp['texts'].append(c['text']);pp['when']=min(pp['when'],c['at'])
over=json.load(open(os.path.join(HERE,'overrides.json'),encoding='utf-8')) if os.path.exists(os.path.join(HERE,'overrides.json')) else {}
CAND_OK=re.compile(r'(世代名|世代の案|案は|案：|案:|②|でどう|どうでしょう|とか|はどう|にしませんか|にしよう)')
rows=[]
for u,p in people.items():
    allt='\n'.join(p['texts'])
    fn=first_note(u)
    first=fn.get('first')
    objective='同期' if first and first>=CUTOFF else ('先輩' if first else '不明')
    declared=None
    if re.search(r'認定.*[？?]',allt) and NEG.search(allt):declared=None
    elif SUP.search(allt):declared='サポーター'
    elif NEG.search(allt) and not YES.search(allt):declared='先輩'
    elif YES.search(allt):declared='同期'
    kubun=declared or objective
    note=[]
    if declared and objective!='不明' and declared!=objective and not(declared=='サポーター'):
        note.append(f'コメントは「{declared}」、最初の記事は{first}で「{objective}」')
    if declared=='先輩' and objective=='同期':note.append('冗談かも')
    if '認定' in allt and re.search(r'[？?]',allt) and objective!='同期':kubun='確認待ち';note.append('本人が「同期に認定して?」と質問')
    if kubun=='不明':kubun='確認待ち';note.append('最初の記事の日付が取れない')
    names=[]
    for t in re.split(r'[\n…！!？?。、,，]',allt):
        if '世代' in t:
            for m in NAME.findall(t):
                m=re.sub(r'^(の|は|で|と|が|を|名は|案は)+','',m)
                m={'まこ世代':'わかまこ世代'}.get(m,m)
                if not re.search(r'(決して|ビット娘を|同期世代)',m) and m not in('黄金世代','同期世代','下半期世代','後輩世代','先輩世代','この世代','新世代','次世代','世代') and len(m)>=3 and '同期' not in m and 'です' not in m and not re.search(r'(参加|宣言|名)世代$',m):
                    names.append(m)
    if re.search(r'(まこ世代|まこの世代|わかまこ世代)',allt) and re.search(r'(賛成|一票|いい|いいね|推し|これで)',allt):names.append('わかまこ世代')
    urls=[x for x in dict.fromkeys(URL.findall(allt)) if not any(h in x for h in ARTICLES)]
    row={'urlname':u,'name':p['nickname'],'icon':p['icon'],'kubun':kubun,'first_note':first,'note_count':fn.get('count'),
         'gen_names':list(dict.fromkeys(names)),'read_urls':urls,'comment':allt[:260],'check':'・'.join(note),'first_comment':p['when'][:10],
         'profile':f'https://note.com/{u}'}
    o=over.get(u,{})
    if o.get('載せない'):continue
    if o.get('区分'):row['kubun']=o['区分'];row['check']=''
    if o.get('世代名'):row['gen_names']=o['世代名']
    if o.get('記事'):row['read_urls']=list(dict.fromkeys(row['read_urls']+o['記事']))  # 返信で書かれた記事URLを手動で足す(返信は読まないため)
    rows.append(row)
json.dump(cache,open(cache_p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
# 3) 旗の記事(タグ)
flags=[];seen=set()
roster_names={r['urlname'] for r in rows}
block_keys=set(over.get('_載せない記事',[]))  # overrides.json: {"_載せない記事":["n記事キー",...]}
for tag in ['黄金世代','2026年下半期組','2026年下半期','2026年下半期黄金世代']:
    for p in range(1,7):
        d=get(f"https://note.com/api/v3/hashtags/{urllib.parse.quote(tag)}/notes?order=new&page={p}")
        if not d:break
        for n in d['data']['notes']:
            if n['key'] in ARTICLES:continue
            if n['key'] in block_keys:continue
            # #黄金世代 は一般的なタグ(アイドル等)なので、名簿に載っている人の記事だけ拾う
            if tag=='黄金世代' and n['user']['urlname'] not in roster_names:continue
            if n['key'] in seen or n['publish_at']<'2026-12-10T22:00':continue
            seen.add(n['key'])
            flags.append({'author':n['user']['nickname'],'urlname':n['user']['urlname'],'icon':n['user'].get('profile_image_url',''),'title':n['name'],'kind':'flag','url':f"https://note.com/{n['user']['urlname']}/n/{n['key']}",'at':n['publish_at'][:16].replace('T',' ')})
        if d['data'].get('is_last_page'):break
        time.sleep(.25)
# 参加リンクつきの記事(コメントURL)も足す
for r in rows:
    for x in r['read_urls']:
        if x not in seen:
            k=x.rstrip('/').split('/')[-1];nd=get(f"https://note.com/api/v3/notes/{k}");time.sleep(.25)
            t=(nd or {}).get('data',{}).get('name') or '(題名が取れませんでした)'
            at=((nd or {}).get('data',{}).get('publish_at') or '')[:16].replace('T',' ')
            flags.append({'author':r['name'],'urlname':r['urlname'],'icon':r['icon'],'title':t,'kind':'read','url':x,'at':at});seen.add(x)
rows.sort(key=lambda r:({'同期':0,'サポーター':1,'先輩':2,'確認待ち':3}.get(r['kubun'],4),r['first_comment']))
gen={}
for r in rows:
    for n in r['gen_names']:gen[n]=gen.get(n,0)+1
# 企画の主催(まこさん・わかモンさん)=名簿の一番上に出す
host_people=[]
HOST_NAMES={'koakumako':'こあく まこ','wakamon_manga':'わかモン'}
for hu,hk in HOSTS.items():
    hd=get(f"https://note.com/api/v2/creators/{hu}");time.sleep(.25)
    hd=(hd or {}).get('data',{})
    hf=first_note(hu)  # 最初の記事の日付(キャッシュ)
    hc=get(f"https://note.com/api/v2/creators/{hu}/contents?kind=note&page=1");time.sleep(.25)
    hcount=((hc or {}).get('data',{}) or {}).get('totalCount') or hf.get('count')  # 記事数は毎回最新
    host_people.append({'first_note':hf.get('first'),'note_count':hcount,'urlname':hu,'name':HOST_NAMES.get(hu,hu),'icon':hd.get('profileImageUrl',''),'profile':f"https://note.com/{hu}",'article':f"https://note.com/{hu}/n/{hk}"})
out={'host_people':host_people,'built':time.strftime('%Y-%m-%d %H:%M',time.gmtime(time.time()+9*3600)),'people':rows,'gen':sorted(gen.items(),key=lambda x:-x[1]),'flags':flags,'hosts':HOSTS,'total_comments':len(comments)}
json.dump(out,open(os.path.join(HERE,'roster.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('人',len(rows),'同期',sum(r['kubun']=='同期' for r in rows),'サポーター',sum(r['kubun']=='サポーター' for r in rows),'先輩',sum(r['kubun']=='先輩' for r in rows),'確認待ち',sum(r['kubun']=='確認待ち' for r in rows),'旗の記事',len(flags),'世代名',len(gen))
