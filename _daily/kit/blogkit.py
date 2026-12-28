"""블로그 글 묶음 공통 도구: 이미지 카드, 본문, 매일 자동 올리기 등록"""
import os,re,shutil,json,html,math,hashlib,datetime
from playwright.sync_api import sync_playwright
TH={"b":("#0B1230","#2B3F9E","#1A2350","#2A3672","#AEB9E6","#4F7CFF"),"t":("#0C211D","#1C7A5E","#17372F","#235345","#B3D6CB","#2BB88A"),"n":("#1E1038","#5B2BC9","#32205A","#49307F","#CDBFEF","#9A6BFF")}
G,R,Y="#4BE0A8","#FF8A73","#FFC145"
def coin(ticker,sz):
    t=html.escape(ticker); return f'''<svg width="{sz}" height="{sz}" viewBox="0 0 400 400"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE29A"/><stop offset=".5" stop-color="#FFB938"/><stop offset="1" stop-color="#D9791B"/></linearGradient><linearGradient id="b" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFE6A8"/><stop offset="1" stop-color="#E08A20"/></linearGradient></defs><ellipse cx="205" cy="372" rx="130" ry="16" fill="#050818" opacity=".6"/><circle cx="214" cy="194" r="160" fill="#A85A10"/><circle cx="198" cy="186" r="160" fill="url(#a)"/><circle cx="198" cy="186" r="130" fill="url(#b)"/><circle cx="198" cy="186" r="130" fill="none" stroke="#B86A14" stroke-width="4"/><text x="198" y="{186+(34 if len(t)<4 else 26)}" text-anchor="middle" font-size="{100 if len(t)<4 else 74}" font-weight="900" fill="#7A3D06" font-family="Noto Sans CJK KR">{t}</text><path d="M75 120 A140 140 0 0 1 150 55" stroke="#fff" stroke-width="12" stroke-linecap="round" fill="none" opacity=".7"/></svg>'''
class Kit:
    def __init__(s,T): s.bg,s.gl,s.bx,s.ch,s.mu,s.ac=T
    def css(s): return f"*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:675px;overflow:hidden;font-family:'Noto Sans CJK KR';color:#fff;word-break:keep-all}}.p{{position:relative;width:1200px;height:675px;padding:46px 62px;background:radial-gradient(circle at 88% 8%,{s.gl} 0,transparent 46%),{s.bg}}}h1{{font-size:50px;font-weight:900;line-height:1.25}}.s{{color:{s.mu};font-size:25px;margin-top:6px}}.x{{background:{s.bx};border-radius:20px;padding:22px 26px}}.f{{position:absolute;left:62px;bottom:22px;font-size:18px;color:{s.mu}}}"
    def head(s,t,u=""): return f'<h1>{t}</h1>'+(f'<div class="s">{u}</div>' if u else "")
    def grid(s,it): return '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;margin-top:40px">'+"".join(f'<div class="x" style="height:184px"><div style="font-size:25px;color:{s.mu}">{a}</div><div style="font-size:38px;font-weight:900;margin-top:24px;white-space:nowrap">{b}</div></div>' for a,b in it)+'</div>'
    def cols(s,it): return '<div style="display:flex;gap:26px;margin-top:32px">'+"".join(f'<div class="x" style="flex:1;height:420px;border-top:10px solid {k}"><div style="font-size:34px;font-weight:900;color:{k}">{t}</div>'+"".join(f'<div style="font-size:27px;font-weight:500;margin-top:22px;line-height:1.4">{q}</div>' for q in l)+'</div>' for t,k,l in it)+'</div>'
    def three(s,it): return '<div style="display:flex;gap:22px;margin-top:36px">'+"".join(f'<div class="x" style="flex:1;height:410px;border-top:10px solid {s.ac}"><div style="font-size:46px;font-weight:900;color:{Y}">{a}</div><div style="font-size:33px;font-weight:900;margin-top:20px;line-height:1.35">{b}</div><div style="font-size:25px;color:{s.mu};margin-top:20px;line-height:1.5">{c}</div></div>' for a,b,c in it)+'</div>'
    def score(s,it): return '<div style="margin-top:34px">'+"".join(f'<div class="x" style="display:flex;align-items:center;height:122px;margin-bottom:18px;border-left:12px solid {k}"><div style="flex:1;font-size:33px;font-weight:700">{a}</div><div style="width:200px;font-size:31px;color:{s.mu}">{b}</div><div style="width:220px;text-align:right;font-size:62px;font-weight:900;color:{k}">{c}</div></div>' for a,b,c,k in it)+'</div>'
    def rows(s,it,w=250,h=94): return '<div style="margin-top:26px">'+"".join(f'<div class="x" style="display:flex;align-items:center;height:{h}px;margin-bottom:13px"><div style="width:{w}px;font-size:31px;font-weight:900;color:{Y}">{a}</div><div style="flex:1;font-size:29px;font-weight:700">{b}</div><div style="font-size:24px;color:{s.mu}">{c}</div></div>' for a,b,c in it)+'</div>'
    def donut(s,it):
        L=2*math.pi*130; o=0; g=""
        for a,v,k in it: q=L*v/100; g+=f'<circle cx="200" cy="200" r="130" fill="none" stroke="{k}" stroke-width="72" stroke-dasharray="{q-3:.1f} {L-q+3:.1f}" stroke-dashoffset="{-o:.1f}" transform="rotate(-90 200 200)"/>'; o+=q
        return f'<div style="display:flex;align-items:center;gap:56px;margin-top:22px"><svg width="430" height="430" viewBox="20 20 360 360">{g}</svg><div style="flex:1">'+"".join(f'<div style="display:flex;align-items:center;font-size:31px;margin:26px 0"><span style="width:26px;height:26px;border-radius:7px;background:{k};margin-right:18px"></span><span style="flex:1;font-weight:500">{a}</span><b style="font-size:40px">{v}%</b></div>' for a,v,k in it)+'</div></div>'
    def line(s,v,lab,ticks,marks,fmt,top):
        X=lambda i:70+i*(980/(len(v)-1)); Yy=lambda q:400-q/top*350; pt=" ".join(f"{X(i):.0f},{Yy(q):.0f}" for i,q in enumerate(v))
        o='<svg width="1076" height="470" style="margin-top:14px">'+"".join(f'<line x1="70" x2="1050" y1="{Yy(t):.0f}" y2="{Yy(t):.0f}" stroke="{s.ch}" stroke-width="2"/><text x="58" y="{Yy(t)+7:.0f}" text-anchor="end" fill="{s.mu}" font-size="20">{t}</text>' for t in ticks)
        o+=f'<polygon points="70,400 {pt} 1050,400" fill="{s.ac}" opacity=".22"/><polyline points="{pt}" fill="none" stroke="{s.ac}" stroke-width="6" stroke-linejoin="round"/>'
        for d,t in marks: i=lab.index(d); o+=f'<line x1="{X(i):.0f}" x2="{X(i):.0f}" y1="70" y2="400" stroke="{Y}" stroke-width="2" stroke-dasharray="6 6"/><text x="{X(i)-10:.0f}" y="64" text-anchor="end" fill="{Y}" font-size="23" font-weight="700">{d} {t}</text>'
        for i,an,dx in ((0,"start",0),(len(v)-1,"end",0)): o+=f'<circle cx="{X(i):.0f}" cy="{Yy(v[i]):.0f}" r="8" fill="#fff"/><text x="{X(i)+dx:.0f}" y="{Yy(v[i])-20:.0f}" text-anchor="{an}" fill="#fff" font-size="27" font-weight="900">{fmt(v[i])}</text>'
        return o+"".join(f'<text x="{X(i):.0f}" y="432" text-anchor="middle" fill="{s.mu}" font-size="20">{lab[i]}</text>' for i in range(0,len(v),max(1,len(v)//6)))+'</svg>'
def shot(g,f):
    from PIL import Image
    g.screenshot(path=f); Image.open(f).convert("RGB").quantize(256,dither=Image.Dither.FLOYDSTEINBERG).save(f)
def render(out,cards,use,thumbs,foot):
    shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={"width":1200,"height":675})
        for t,ks in use.items():
            K=Kit(TH[t]); C=cards(K)
            for k in ks.split():
                g.set_content(f'<meta charset=utf-8><style>{K.css()}</style><div class="p">{C[k]}<div class="f">{foot}</div></div>'); shot(g,f"{out}/{t}_{k}.png")
                bad=g.evaluate("[...document.querySelectorAll('.p *')].filter(n=>!n.closest('svg')&&!n.classList.contains('f')&&(n.scrollWidth>n.clientWidth+3&&n.clientWidth>0&&getComputedStyle(n).display!='inline'||n.getBoundingClientRect().bottom>642)).map(n=>n.textContent.slice(0,30))")
                if bad: print("넘침",t,k,bad[:3])
        g.set_viewport_size({"width":1280,"height":720})
        base="<meta charset=utf-8><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;font-family:'Noto Sans CJK KR';font-weight:900;color:#fff;position:relative;word-break:keep-all}div{position:absolute;white-space:nowrap}</style>"
        for t,h in thumbs.items(): g.set_content(base+h); shot(g,f"{out}/{t}_thumb.png")
        b.close()
    from PIL import Image
    f=sorted(os.listdir(out)); s=Image.new("RGB",(1920,360*((len(f)+2)//3)))
    for i,x in enumerate(f): s.paste(Image.open(f"{out}/{x}").convert("RGB").resize((640,360)),(i%3*640,i//3*360))
    s.save(out+"_sheet.jpg"); print(len(f),"장",f)
h2=lambda t:f"<h2>{t}</h2>\n"; p=lambda t:f"<p>{t}</p>\n"
OP="{{의견}}"  # 도우미가 의견을 넣거나 비우는 자리. 본문마다 정확히 1번
class Post:
    """t: b=블로그스팟, t=티스토리(둘 다 HTML), n=네이버(글자만). h(카드이름)은 이미지를 등록하고 자리표시를 돌려준다."""
    PN=dict(b="blogspot",t="tistory",n="naver")
    def __init__(s,t,img): s.t=t; s.img=img; s.f=[]; s.pre="사진" if t=="n" else "이미지"
    def h(s,k): s.f.append(f"{s.img}/{s.t}_{k}.png"); n=len(s.f); return f"[사진 {n:02d}]\n\n" if s.t=="n" else f"<p>[이미지 {n:02d}]</p>\n"
    def w(s,body,**m):
        assert body.count(OP)==1,"의견 자리는 1번"
        assert re.findall(r"\[(?:이미지|사진) (\d+)\]",body)==[f"{i+1:02d}" for i in range(len(s.f))],"이미지 번호"
        tg=m["tags"]; assert len(tg)==len(set(tg)) and all(re.fullmatch(r"[가-힣A-Za-z0-9 ]+",x) for x in tg),"태그 겹침이나 특수문자"
        if s.t=="b": assert len(",".join(tg))<=200 and len(tg)<=20 and re.fullmatch(r"[a-z0-9-]{3,60}",m["slug"]) and m["desc"],"라벨 20개 200자, slug, desc"
        if s.t=="t": assert len(tg)<=10,"티스토리 태그 10개"
        if s.t=="n":
            assert len(tg)<=30 and "#" not in body and not any(" " in x for x in tg),"네이버 태그 30개, 본문에 # 쓰지 않기"
            body=body.rstrip()+"\n\n"+" ".join("#"+x for x in tg)+"\n"; m.setdefault("note","주제: 비즈니스·경제\nAI 활용 표시: 켜기")
        return dict(body=body,images=[f"{s.pre}_{i+1:02d}.png" for i in range(len(s.f))],src=s.f,**m)
def register(repo,id,name,date,b,t,n):
    """저장소에 이미지와 글을 넣고 queue.json에 등록한다. 그 뒤 git add, commit, push."""
    assert re.fullmatch(r"[a-z0-9-]{3,60}",id); datetime.date.fromisoformat(date)
    J=dict(id=id,name=name,date=date); os.makedirs(f"{repo}/{id}",exist_ok=True); os.makedirs(f"{repo}/_daily/items",exist_ok=True)
    for p,m in (("blogspot",b),("tistory",t),("naver",n)):
        m=dict(m); m["files"]={}; m["folder"]=p
        for i,(nm,f) in enumerate(zip(m["images"],m.pop("src")),1):
            d=open(f,"rb").read(); path=f"{id}/{p}-{i:02d}-{hashlib.sha1(d).hexdigest()[:8]}.png"; open(f"{repo}/{path}","wb").write(d); m["files"][nm]=path
        J[p]=m
    json.dump(J,open(f"{repo}/_daily/items/{id}.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    q=f"{repo}/_daily/queue.json"; Q=json.load(open(q,encoding="utf-8")) if os.path.exists(q) else {"items":[]}
    Q["items"]=[x for x in Q["items"] if x["id"]!=id]+[dict(id=id,date=date,name=name)]
    json.dump(Q,open(q,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print("등록",id,date,{p:len(J[p]["images"]) for p in ("blogspot","tistory","naver")})
def phone(m,out):
    """휴대폰으로 보낼 네이버 사진과 글"""
    shutil.rmtree(out,ignore_errors=True); os.makedirs(out); fs=[]
    for i,f in enumerate(m["src"],1): fs.append(shutil.copy(f,f"{out}/사진_{i:02d}.png"))
    return fs,m["title"],m["body"].replace(OP,"")
CALC='<div id="coincalc" data-price="40.8" style="max-width:560px;margin:24px auto;padding:24px;border-radius:16px;background:#0D1330;color:#fff;font-family:sans-serif;box-sizing:border-box"><div style="font-size:21px;font-weight:700;margin-bottom:14px">세이코인 손익 계산기</div><label style="display:block;margin:10px 0">내 매수가 (원)<input data-k="buy" type="number" min="0" step="any" value="289" style="width:100%;box-sizing:border-box;padding:11px;margin-top:5px;border:0;border-radius:9px;font-size:17px;color:#111;background:#fff"></label><label style="display:block;margin:10px 0">투자금 (원)<input data-k="amt" type="number" min="0" step="any" value="1000000" style="width:100%;box-sizing:border-box;padding:11px;margin-top:5px;border:0;border-radius:9px;font-size:17px;color:#111;background:#fff"></label><label style="display:block;margin:10px 0">현재가 (원)<input data-k="now" type="number" min="0" step="any" value="40.8" style="width:100%;box-sizing:border-box;padding:11px;margin-top:5px;border:0;border-radius:9px;font-size:17px;color:#111;background:#fff"></label><div data-k="out" aria-live="polite" style="margin-top:16px;padding:16px;border-radius:12px;background:#1A2350;line-height:1.7;font-size:17px"></div><div style="font-size:13px;color:#AEB9E6;margin-top:10px">현재가는 2026.12.28 업비트 기준이며 직접 바꿀 수 있습니다. 수수료는 제외했습니다.</div></div><script>(function(){var r=document.getElementById(\'coincalc\'),q=function(k){return r.querySelector(\'[data-k="\'+k+\'"]\')},f=function(n){return Math.round(n).toLocaleString(\'ko-KR\')};function go(){var b=+q(\'buy\').value,a=+q(\'amt\').value,n=+q(\'now\').value,o=q(\'out\');if(!(b>0&&a>0&&n>0)){o.textContent=\'세 칸 모두 0보다 큰 숫자를 넣어 주세요.\';return}var p=(n/b-1)*100,v=a*n/b,m=b/n;o.innerHTML=\'수익률 <b style="color:\'+(p<0?\'#FF8A73\':\'#4BE0A8\')+\'">\'+(p>=0?\'+\':\'\')+p.toFixed(1)+\'%</b><br>지금 가치 <b>\'+f(v)+\'원</b> (\'+(v>=a?\'+\':\'\')+f(v-a)+\'원)<br>\'+(m>1?\'본전까지 <b>\'+m.toFixed(1)+\'배</b> 올라야 합니다.\':\'이미 본전을 넘었습니다.\')}r.addEventListener(\'input\',go);go()})();</script>'
def coincalc(name,price,buy,date):
    """손익 계산기. 내 매수가(처음 값 buy), 투자금, 현재가(price)"""
    return CALC.replace("세이코인",name).replace('data-price="40.8"',f'data-price="{price}"').replace('value="289"',f'value="{buy}"').replace('value="40.8"',f'value="{price}"').replace("2026.12.28",date)+"\n"
