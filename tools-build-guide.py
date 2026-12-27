import markdown,re,sys
md=open('guide/guide.md').read()
M=lambda t:markdown.markdown(t,extensions=['tables','nl2br','sane_lists'])
title,rest=md.split('\n',1)
parts=re.split(r'\n(?=## )',rest)
out=[]
def circ(h):return re.sub(r'([①-⑳])',r'<span class="no">\1</span>',h)
for i,p in enumerate(parts):
  p=p.strip().strip('-').strip()
  if not p:continue
  if i==0:out.append('<section class="intro">'+circ(M(p))+'</section>');continue
  head,body=p.split('\n',1) if '\n' in p else (p,'')
  chunks=re.split(r'\n(?=!\[)',body)
  html='<section><h2>'+head[3:]+'</h2>'
  for c in chunks:
    c=c.strip().rstrip('-').strip()
    m=re.match(r'!\[([^\]]*)\]\(([^)]+)\)\s*',c)
    if m:
      txt=c[m.end():]
      html+=f'<div class="row"><figure><img src="{m.group(2)}" alt="{m.group(1)}" loading="lazy"></figure><div class="txt">{circ(M(txt))}</div></div>'
    elif c:html+='<div class="txt solo">'+circ(M(c))+'</div>'
  out.append(html+'</section>')
body='\n'.join(out)
body=re.sub(r'(https://cozyhouse123\.github\.io/repair-calc/)(?![^<]*</a>)',r'<a href="\1">\1</a>',body)
css='''
:root{--ink:#1a1817;--mut:#6b645d;--cl:#990f3d;--line:#e3ddd4;--bg:#f6efe6;--red:#ff2d55}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Pretendard Variable',Pretendard,system-ui,sans-serif;line-height:1.75;font-size:16px;word-break:keep-all}
header{background:#cfe9f8;padding:28px 20px 22px}header .w{max-width:1040px;margin:auto}
main{max-width:1040px;margin:auto;padding:8px 20px 60px}
h1{font-size:28px;margin:0 0 6px;line-height:1.3}
h2{font-size:22px;margin:0 0 14px;color:var(--cl)}h3{font-size:17px;margin:22px 0 6px}
section{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;margin:22px 0}
section.intro{background:none;border:0;padding:8px 0}
.row{display:grid;grid-template-columns:minmax(0,360px) 1fr;gap:28px;align-items:start}
.row+.row{margin-top:26px;padding-top:26px;border-top:1px dashed var(--line)}
figure{margin:0;position:sticky;top:14px}
img{display:block;width:100%;border:1px solid var(--line);border-radius:14px;box-shadow:0 2px 10px rgba(0,0,0,.06);background:#fff}
.txt>:first-child{margin-top:0}.lead{font-weight:800;font-size:17px}.solo{margin-top:16px}
strong{background:linear-gradient(transparent 58%,#ffe58a 58%);padding:0 2px;font-weight:700}
.no{display:inline-flex;align-items:center;justify-content:center;font-size:0;width:22px;height:22px;border-radius:50%;background:var(--red);color:#fff;vertical-align:-4px;margin-right:6px;text-indent:0}
.no::after{font-size:13px;font-weight:700;content:attr(data-n)}
ul,ol{padding-left:20px}li{margin:6px 0}.txt>ul{list-style:none;padding-left:0}.txt>ul>li{padding-left:30px;text-indent:-30px}.txt>ul>li>ul{text-indent:0}ul ul{margin:4px 0}ul ul li{margin:2px 0}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin-top:14px}th,td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left}th{background:#f1ebe2}td:nth-child(n+2),th:nth-child(n+2){text-align:right}
a{color:var(--cl)}.cta{display:inline-block;margin-top:14px;background:var(--cl);color:#fff;padding:10px 18px;border-radius:10px;text-decoration:none;font-weight:600}
@media (max-width:760px){.row{grid-template-columns:1fr;gap:12px}figure{position:static;max-width:390px;margin:auto}section{padding:18px 16px}}
'''
html=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>집 수리수리 마수리 사용 안내</title><link rel="icon" type="image/png" href="../icon-192.png">
<link rel="stylesheet" href="../fonts/pretendardvariable-dynamic-subset.css"><style>{css}</style></head><body>
<header><div class="w"><h1>집 수리수리 마수리 사용 안내</h1><div>임장 후 휴대폰으로 수리비 어림하기</div><a class="cta" href="../">계산기 열기</a></div></header>
<main>{body}</main></body></html>'''
# number badges: data-n with digit
html=re.sub(r'<span class="no">([①-⑳])</span>',lambda m:f'<span class="no" data-n="{ord(m.group(1))-0x245F}">{m.group(1)}</span>',html)
html=html.replace('<strong>'+'임장을 다녀온 뒤','<b class="lead">임장을 다녀온 뒤',1).replace('계산기입니다.</strong>','계산기입니다.</b>',1)
open('guide/index.html','w').write(html)
