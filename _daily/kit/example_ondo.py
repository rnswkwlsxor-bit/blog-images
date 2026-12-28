from blogkit import *
import datetime as D
V=[559,552,543,520,525,550,498,505,498,482,509,498,487,478,462,413,429,419,425,405,405,388,387,386,396,379,383,389,390,391,377,377,378,373,363,314,308,315,306,304,314,300,295,290,289,274,272,273,279,293,303,257,201,212,218,222,216,208,205,195]
L=[(D.date(2026,10,30)+D.timedelta(i)).strftime("%m.%d") for i in range(len(V))]; assert len(V)==60 and L[-1]=="12.28" and V[L.index("12.19")]==303
N=195; r=lambda a,b=N:round((b/a-1)*100)
print("고점",r(3066),"상장고",r(1907),"상장종",r(1713),"12.19",r(303),"52주",r(824),"25년7/30일",(2108/1921-1)*100,(1928/1921-1)*100,"26년",(507/569-1)*100,(412/569-1)*100,"물량(억원)",19.4*N,"유통비",19.4/48.69,"공모대비",.145/.055)
def cards(K):
    C={}
    C["profile"]=K.head("온도파이낸스(ONDO), 어떤 코인일까?","미국 국채와 주식을 코인처럼 거래하게 만드는 플랫폼")+K.grid([("업비트 현재가","195원"),("시가총액","약 9,460억 원"),("시총 순위","76위"),("유통량","약 48.7억 개"),("업비트 원화 상장","2024.06.14"),("다음 락업 해제","2027.01.18")])
    C["unlock"]=K.head('하루에 <span style="color:%s">19억 4,000만 개</span>'%Y,"1월 18일 락업 해제 물량, 지금 유통량과 비교")+f'<div style="margin-top:36px"><div style="font-size:28px;font-weight:700">지금 유통되는 물량</div><div style="height:84px;width:100%;background:{K.ac};border-radius:14px;margin-top:10px;font-size:42px;font-weight:900;line-height:80px;padding-left:28px">48.7억 개</div><div style="font-size:28px;font-weight:700;margin-top:28px">1월 18일에 풀리는 물량</div><div style="height:84px;width:39.8%;background:{Y};color:#2B1B00;border-radius:14px;margin-top:10px;font-size:42px;font-weight:900;line-height:80px;padding-left:28px">19.4억 개</div></div><div style="display:flex;gap:22px;margin-top:30px">'+"".join(f'<div class="x" style="flex:1;height:108px;padding:14px 24px"><div style="font-size:22px;color:{K.mu}">{a}</div><div style="font-size:36px;font-weight:900">{b}</div></div>' for a,b in [("유통량 대비","약 40%"),("지금 가격으로","약 3,780억 원"),("다른 집계로는","17.1억 개")])+'</div>'
    C["past"]=K.head("지난 두 번은 어땠을까?","락업 해제 전날 종가와 비교한 업비트 가격 변화")+'<div style="display:flex;gap:26px;margin-top:34px">'+"".join(f'<div class="x" style="flex:1;height:420px;border-top:10px solid {k}"><div style="font-size:36px;font-weight:900">{y}</div><div style="font-size:25px;color:{K.mu};margin-top:4px">전날 종가 {c}</div>'+"".join(f'<div style="display:flex;align-items:center;justify-content:space-between;margin-top:26px"><span style="font-size:32px;font-weight:700">{a}</span><b style="font-size:66px;color:{G if v[0]=="+" else R}">{v}</b></div>' for a,v in it)+'</div>' for y,c,k,it in [("2025년 1월 18일","1,921원",G,[("7일 뒤","+10%"),("30일 뒤","+0.4%")]),("2026년 1월 18일","569원",R,[("7일 뒤","-11%"),("30일 뒤","-28%")])])+'</div>'
    C["chart"]=K.head(f'두 달 만에 <span style="color:{R}">559원 → 195원</span>',"업비트 일별 종가 (원)")+K.line(V,L,(0,200,400,600),[("12.19","법원 판결 직후")],lambda v:f"{v}원",640)
    C["why"]=K.head("왜 이렇게 떨어졌을까?","12월 19일 이후 악재 3개가 겹쳤다")+K.three([("경영권","누가 회사를 이끄나","창업자가 세상을 떠난 뒤 유족과 경영진이 소송 중. 12월 18일 법원이 유족 손을 들어줌"),("물량","1월 18일 락업 해제","유통량의 약 40%에 해당하는 물량이 풀릴 예정"),("상속세","2월 24일 납부 기한","유산에 코인이 많아 세금을 내려고 팔 수 있다는 걱정. 매각 계획은 공개되지 않음")])
    C["schedule"]=K.head("꼭 봐야 할 날짜","두 달 안에 큰 일정이 몰려 있다")+K.rows([("1월 12일","사업 자금 대출 한도 만기","최대 1.5억 달러"),("1월 18일","락업 해제","약 19.4억 개"),("1월 말","경영권 관련 재판","남은 쟁점"),("2월 24일","창업자 유산 상속세 기한","약 4억 달러 추정")],w=200,h=100)
    C["outlook"]=K.head("2027년, 무엇을 봐야 할까?")+K.cols([("기대할 점",G,["플랫폼에 맡겨진 자산이 40억 달러를 넘음","미국 주식 토큰만 약 15억 달러","회사는 사업을 정상 운영 중이라고 밝힘"]),("조심할 점",R,["1월 18일 전후로 가격이 크게 흔들릴 수 있음","경영권 다툼이 아직 끝나지 않음","회사가 커져도 코인 가격이 오른다는 보장은 없음"])])
    C["investors"]=K.head("누가 투자했을까?","유명 투자사가 초기에 들어왔다")+K.rows([("2021.08","판테라 캐피털 주도","400만 달러"),("2022.04","파운더스 펀드 · 판테라 공동 주도","2,000만 달러"),("2022.05","코인리스트 공개 판매 (1만 8천 명 이상)","약 1,000만 달러")],w=190,h=104)+f'<div class="x" style="margin-top:6px;height:92px;display:flex;align-items:center;background:{K.ac};font-size:30px;font-weight:900">공개 판매가 개당 0.055달러 → 지금 약 0.145달러</div>'
    C["alloc"]=K.head("100억 개, 어떻게 나눴을까?")+K.donut([("생태계 성장",52.1,"#4F7CFF"),("프로토콜 개발",33.0,"#35C2A1"),("투자사 (비공개 판매)",12.9,"#FF7A59"),("커뮤니티 공개 판매",2.0,"#FFC145")])
    C["score"]=K.head("업비트에서 산 사람들의 성적표","지금까지 들고 있다면? (현재가 195원 기준)")+K.score([("상장일 종가 (2024.06.14)","1,713원",f"{r(1713)}%",R),("업비트 최고가 (2024.12)","3,066원",f"{r(3066)}%",R),("판결 직후 종가 (2026.12.19)","303원",f"{r(303)}%",R)])
    return C
c=lambda s:coin("ONDO",s)
TB={"b":f'''<body style="background:#0A1436"><svg style="position:absolute;inset:0" width="1280" height="720"><polygon points="820,0 1280,0 1280,720 640,720" fill="#D7263D"/></svg><div style="left:60px;top:54px;font-size:84px">1월 18일, 하루에</div><div style="left:52px;top:176px;font-size:210px;letter-spacing:-10px;color:#FFE14A;line-height:1.15">19억 개</div><div style="left:60px;bottom:50px;font-size:72px">온도코인 물량 풀린다</div><div style="right:56px;top:300px">{c(330)}</div></body>''',
"t":f'''<body style="background:#0A2A22"><div style="right:-120px;top:-120px;width:760px;height:760px;border-radius:50%;background:#13694F"></div><div style="left:60px;top:56px;font-size:80px">온도코인 고점 대비</div><div style="left:50px;top:166px;font-size:250px;letter-spacing:-10px;color:#FF8A73;line-height:1.15">-94%</div><div style="left:60px;bottom:52px;font-size:66px">투자한 VC와 앞으로의 일정</div><div style="right:70px;top:190px">{c(330)}</div></body>''',
"n":f'''<body style="background:#2A1260"><svg style="position:absolute;inset:0" width="1280" height="720"><polyline points="620,150 760,210 850,180 960,420 1040,390 1190,590" fill="none" stroke="#FF6B57" stroke-width="24" stroke-linejoin="round" stroke-linecap="round"/><polygon points="1232,640 1140,610 1222,536" fill="#FF6B57"/></svg><div style="left:60px;top:56px;font-size:84px">9일 만에</div><div style="left:50px;top:176px;font-size:230px;letter-spacing:-10px;color:#FFE14A;line-height:1.15">-36%</div><div style="left:60px;bottom:52px;font-size:74px">온도코인, 무슨 일?</div><div style="right:70px;top:40px">{c(230)}</div></body>'''}
render("ondo_img",cards,{"b":"profile unlock past chart why schedule outlook","t":"investors alloc score schedule outlook","n":"score why past schedule"},TB,"2026.12.28 저녁 7시 기준")
U=dict(up=("업비트 시세","https://api.upbit.com/v1/candles/days?market=KRW-ONDO&count=60"),cg=("코인게코","https://www.coingecko.com/en/coins/ondo"),en=("ETHNews","https://ethnews.com/ondo-selloff-puts-january-funding-and-token-unlocks-in-focus/"),bm=("블록미디어","https://www.blockmedia.co.kr/archives/1181795"),ct=("코인텔레그래프","https://cointelegraph.com/news/ondo-founder-mother-win-battle-control"),gl=("코인글래스 락업 일정","https://www.coinglass.com/currencies/ONDO/vesting"),bw=("블록웍스 공시","https://blockworks.com/token-transparency/filing/ondo/7d2a4c24-0b4d-40d3-94c6-3504bc5d0b74"),of=("온도파이낸스 공식","https://ondo.finance/"),tb=("더블록","https://www.theblock.co/news/deals/2022-07-06-ondo-finance-raises-10-million-in-public-token-sale-156116"),gt=("게이트 자료","https://www.gate.com/learn/articles/beyond-u-s-treasuries-rwa-ondo-finance-needs-more/1648"))
S=lambda *k:p("<b>출처:</b> "+" · ".join(f'<a href="{U[x][1]}" target="_blank" rel="noopener">{U[x][0]}</a>' for x in k))
END=p("이 글은 정보 정리이며 매수나 매도 권유가 아닙니다. 가격은 2026년 12월 28일 저녁 7시 기준입니다.")
b=Post("b","ondo_img")
t=b.h("thumb")+p("온도파이낸스(ONDO, 온도코인)의 락업이 <b>2027년 1월 18일</b>에 크게 풀립니다. 물량은 약 19억 4,000만 개로, 지금 유통량의 약 40%입니다. 지난 두 번의 락업 해제 때 가격이 어땠는지, 이번에는 무엇이 다른지 정리했습니다.")
t+="<p><b>3줄 요약</b></p>\n<ul><li>1월 18일 약 19억 4,000만 개, 지금 가격으로 약 3,780억 원어치가 풀릴 예정입니다.</li><li>락업 해제 30일 뒤 가격은 2025년에 거의 그대로였고, 2026년에는 28% 떨어졌습니다.</li><li>이번에는 경영권 소송과 상속세 일정까지 겹쳐 있습니다.</li></ul>\n<!--more-->\n"
t+=h2("온도파이낸스는 어떤 코인?")+b.h("profile")+p("미국 국채나 주식 같은 실제 자산을 블록체인에서 거래할 수 있게 만드는 플랫폼입니다. ONDO는 운영 방향을 투표로 정할 때 쓰는 코인이며, 회사 주식이 아닙니다.")
t+=h2("얼마나 풀리나?")+b.h("unlock")+p("집계하는 곳마다 숫자가 다릅니다. 디파이라마는 1월 17일 약 17억 1,000만 개로 보고, 이 가운데 실제로 시장에 나올 수 있는 물량은 약 9억 2,000만 개로 추정합니다. 풀린다고 모두 바로 팔리는 것은 아닙니다.")
t+=h2("지난 락업 해제 때 가격은?")+b.h("past")+p("같은 규모의 물량이 풀렸는데 결과는 달랐습니다. 당시 시장 분위기도 함께 영향을 주었기 때문에 락업 때문이라고만 볼 수는 없습니다.")
t+=h2("최근 두 달 가격")+b.h("chart")+p("10월 30일 559원이던 가격이 195원까지 내려왔습니다. 특히 12월 20일과 21일 이틀 동안 303원에서 201원으로 떨어졌습니다.")
t+=h2("온도코인 하락 이유 3가지")+b.h("why")+p("미국 델라웨어 법원은 12월 18일 창업자 유족의 대표 선임이 유효하다고 판단했습니다. 다만 기존 경영진이 당분간 대표 직무를 대신하고 있고, 남은 쟁점의 재판은 1월 말로 예상됩니다.")
t+=h2("내 손익 계산해 보기")+coincalc("온도코인",195,303,"2026.12.28 저녁")
t+=h2("앞으로의 일정")+b.h("schedule")+p("1월 12일에는 주식 토큰 사업을 뒷받침하는 대출 한도의 만기도 있습니다. 연장된다는 보장은 없다고 공시되어 있습니다.")
t+=h2("온도파이낸스 2027년 전망")+b.h("outlook")+p("사업 규모는 커지고 있지만 코인 가격은 반대로 움직였습니다. 회사의 성장과 코인 가격은 나누어 봐야 합니다.")
t+=h2("자주 묻는 질문")+p("<b>락업 해제가 무슨 뜻인가요?</b><br>팔 수 없게 묶어 둔 코인을 팔 수 있게 풀어 주는 것입니다.")+p("<b>이번이 마지막인가요?</b><br>아닙니다. 2028년 1월에 약 19억 4,000만 개, 2029년 1월에 약 7억 9,000만 개가 더 예정되어 있습니다.")+p("<b>온도코인은 업비트에 언제 상장됐나요?</b><br>원화 마켓 거래는 2024년 6월 14일에 시작됐고, 그날 1,713원에 마감했습니다.")
t+=OP+END+S("up","cg","en","gl","bm","ct","of")
B_=b.w(t,title="온도파이낸스(ONDO) 1월 18일 19억 개 풀린다, 지난 락업 해제 때 가격은?",tags="온도파이낸스 온도코인 ONDO 락업해제 온도코인전망 온도코인시세 온도코인락업 온도파이낸스전망 RWA코인 실물자산토큰화 업비트 알트코인 코인전망 코인뉴스 가상자산".split(),slug="ondo-unlock-january-2027",desc="온도파이낸스(ONDO) 락업이 2027년 1월 18일 약 19억 4천만 개 풀립니다. 지난 두 번의 락업 해제 때 가격, 하락 이유, 앞으로의 일정과 손익 계산기를 정리했습니다.")
b=Post("t","ondo_img")
t=b.h("thumb")+p("온도코인(ONDO)은 업비트 최고가 3,066원에서 <b>195원까지 약 94%</b> 내려왔습니다. 어떤 투자사가 들어왔는지, 물량은 어떻게 나뉘었는지, 앞으로 봐야 할 날짜는 언제인지 정리했습니다.")
t+=h2("온도코인은 어떤 코인?")+p("온도파이낸스는 미국 국채와 주식을 블록체인에서 거래할 수 있게 만드는 회사입니다. 공식 사이트 기준으로 달러 수익 상품(USDY)에 약 23억 7,000만 달러, 주식 토큰에 약 15억 3,000만 달러가 맡겨져 있습니다. ONDO는 운영 투표에 쓰는 코인입니다.")
t+=h2("온도파이낸스 투자사(VC)는 어디?")+b.h("investors")+p("판테라 캐피털과 파운더스 펀드가 투자를 이끌었습니다. 공개 판매에 참여한 사람의 매수가는 개당 0.055달러였으니, 지금 가격으로도 2.6배 정도입니다. 초기 참여자는 아직 이익이라 팔 여지가 남아 있습니다.")
t+=h2("발행량과 물량 배분")+b.h("alloc")+p("전체 100억 개 가운데 85%가 생태계 성장과 프로토콜 개발 몫입니다. 추가 발행 계획은 없지만, 묶여 있는 물량이 2029년까지 매년 1월에 풀립니다.")
t+=h2("업비트 초기 상장가")+b.h("score")+p("2024년 6월 14일 1,524원에 거래를 시작해 1,907원까지 올랐고, 1,713원에 마감했습니다. 같은 해 12월 3,066원이 업비트 최고가입니다.")
t+=h2("온도파이낸스 경영권 분쟁")+p("창업자가 올해 5월 세상을 떠난 뒤 유족과 기존 경영진이 회사 운영권을 두고 소송을 벌이고 있습니다. 12월 18일 법원은 유족의 대표 선임이 유효하다고 판단했지만, 이전 명령에 따라 기존 경영진이 당분간 대표 직무를 대신합니다. 회사는 사업을 정상적으로 운영하고 있다고 밝혔습니다.")
t+=h2("앞으로의 일정")+b.h("schedule")+p("가장 큰 날은 1월 18일입니다. 약 19억 4,000만 개가 풀릴 예정이며, 다른 집계로는 약 17억 1,000만 개입니다.")
t+=h2("온도코인 전망: 호재와 위험")+b.h("outlook")+p("사업은 커지고 있지만 물량과 소송이라는 부담이 남아 있습니다. 1월 말까지는 뉴스 하나에 가격이 크게 움직일 수 있습니다.")
t+=OP+END+S("up","bw","tb","gt","en","bm","ct","of")
T_=b.w(t,title="온도코인(ONDO) 전망: VC 투자사, 업비트 상장가, 경영권 분쟁과 락업 일정 총정리",tags=["온도파이낸스","온도코인","ONDO","온도코인 전망","락업 해제","RWA 코인","업비트 상장","알트코인","온도코인 시세","코인 투자사"],slug="ondo-vc-unlock")
b=Post("n","ondo_img")
t=b.h("thumb")+"""온도코인이 12월 19일 303원에서 28일 195원까지 내려왔습니다.
9일 만에 약 36% 하락입니다.
무슨 일이 있었는지, 앞으로 언제를 봐야 하는지 정리했습니다.

■ 업비트에서 산 사람들은 지금?

"""+b.h("score")+"""상장일 종가에 산 사람은 -89%,
2024년 12월 최고가에 산 사람은 -94%입니다.

■ 갑자기 떨어진 이유

"""+b.h("why")+"""경영권 소송, 락업 해제, 상속세까지
불안한 소식 3개가 한꺼번에 겹쳤습니다.

■ 지난 두 번의 락업 해제는?

"""+b.h("past")+"""2025년에는 30일 뒤에도 가격이 비슷했고
2026년에는 30일 뒤 28% 떨어졌습니다.
같은 물량이어도 결과는 달랐습니다.

■ 달력에 표시할 날짜

"""+b.h("schedule")+"""가장 중요한 날은 1월 18일입니다.
지금 유통량의 약 40%에 해당하는 물량이 풀릴 예정입니다.

{{의견}}※ 투자 권유가 아니며, 가격은 2026년 12월 28일 저녁 7시 업비트 기준입니다.
※ 자료: 업비트, 블록미디어, ETHNews, 코인텔레그래프

"""
N_=b.w(t,title="온도코인 9일 만에 -36%, 무슨 일이 있었나 (1월 18일 꼭 확인하세요)",tags="온도코인 온도파이낸스 ONDO 온도코인전망 온도파이낸스전망 온도코인시세 온도코인락업 온도코인락업해제 락업해제 코인락업 온도코인하락이유 온도코인업비트 온도파이낸스업비트 ONDO코인 온도코인상장가 온도파이낸스경영권분쟁 RWA RWA코인 실물자산토큰화 국채토큰화 주식토큰화 업비트 업비트코인 알트코인 알트코인전망 코인전망 코인뉴스 코인일정 가상자산 암호화폐".split())
import sys
register(sys.argv[1],"ondo-unlock-2027","온도파이낸스 ONDO 락업 해제","2026-12-28",B_,T_,N_)
print(phone(N_,"phone")[1])
