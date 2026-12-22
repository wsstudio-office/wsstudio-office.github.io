# WSStudio ホームページ：blog/記事_原稿/*.md から、このサイトの中の記事ページ(blog/<slug>/index.html)を作る
# 使い方：python3 作成スクリプト_ブログ記事.py  →  そのあと 作成スクリプト_ブログ一覧.py
# 原稿の1行目は「# 題」。2行目以降の頭に「slug: 」「lead: 」「tag: 」「date: 」を書く。見出しは「## 」、箇条書きは「- 」、番号は「1. 」
import os, re, html, json
d=os.path.dirname(os.path.abspath(__file__)); src=os.path.join(d,'記事_原稿')
CSS=''':root{--bg:#fdfcf8;--ink:#3e3a3c;--sub:#7d7478;--mintd:#5f9c86;--line:#e9e1d6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Maru Gothic",sans-serif;font-weight:500;line-height:1.9;word-break:auto-phrase}
.wrap{max-width:720px;margin:0 auto;padding:0 24px}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 0}
.logo{text-decoration:none;color:var(--ink)}.logo b{font-weight:900;font-size:22px;display:block;line-height:1.1}.logo small{font-size:10.5px;color:var(--sub);letter-spacing:.1em}
header a.back{font-size:14px;color:var(--ink);font-weight:700;text-decoration:none}
.meta{font-size:12px;color:var(--mintd);font-weight:700;margin:26px 0 0}
h1{font-size:28px;font-weight:900;line-height:1.5;margin:4px 0 14px;font-feature-settings:"palt"}
h2{font-size:20px;font-weight:900;margin:44px 0 10px;padding-top:22px;border-top:1px solid var(--line);font-feature-settings:"palt"}
p{margin:0 0 18px;font-size:16px}.note{font-size:13px;color:var(--sub)}
ul,ol{margin:0 0 18px;padding-left:1.4em}li{margin:4px 0}
a{color:var(--mintd);font-weight:700}
.cta{display:block;margin:28px 0 8px;padding:18px 20px;border:2px solid var(--mintd);border-radius:6px;text-decoration:none;color:var(--ink)}
.cta small{display:block;font-size:12px;color:var(--mintd)}
footer{border-top:1px solid var(--line);margin-top:48px;padding:24px 0 40px;font-size:13px;color:var(--sub)}'''
def inline(t):
    t=html.escape(t)
    return re.sub(r'(https?://[^\s<]+|[\w.]+@[\w.]+)',lambda m:f'<a href="{"mailto:" if "@" in m.group(1) and not m.group(1).startswith("http") else ""}{m.group(1)}">{m.group(1)}</a>',t)
def build(path):
    L=open(path,encoding='utf-8').read().split('\n'); title=L[0][2:].strip(); meta={}; body=[]
    for l in L[1:]:
        m=re.match(r'^(slug|lead|tag|date): (.+)$',l)
        if m: meta[m.group(1)]=m.group(2).strip()
        else: body.append(l)
    out=[]; i=0
    while i<len(body):
        l=body[i]
        if not l.strip(): i+=1; continue
        if l.startswith('## '): out.append(f'<h2>{html.escape(l[3:])}</h2>'); i+=1; continue
        if l.startswith('- ') or re.match(r'^\d+\. ',l):
            tag='ul' if l.startswith('- ') else 'ol'; items=[]
            while i<len(body) and (body[i].startswith('- ') or re.match(r'^\d+\. ',body[i])): items.append('<li>'+inline(re.sub(r'^(- |\d+\. )','',body[i]))+'</li>'); i+=1
            out.append(f'<{tag}>'+''.join(items)+f'</{tag}>'); continue
        para=[]
        while i<len(body) and body[i].strip() and not body[i].startswith(('## ','- ')) and not re.match(r'^\d+\. ',body[i]): para.append(body[i]); i+=1
        if len(para)==2 and para[1].startswith('https://wsstudio-office.github.io/'):
            out.append(f'<a class="cta" href="{para[1].replace("https://wsstudio-office.github.io","")}"><small>WSStudioのページ</small>{html.escape(para[0])}</a>')
        else:
            cls=' class="note"' if para[0].startswith('(') and para[-1].endswith(')') else ''
            out.append(f'<p{cls}>'+'<br>'.join(inline(p) for p in para)+'</p>')
    url=f'https://wsstudio-office.github.io/blog/{meta["slug"]}/'
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":title,"datePublished":meta["date"],"author":{"@type":"Organization","name":"WSStudio"},"mainEntityOfPage":url},ensure_ascii=False)
    page=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}｜WSStudio</title>
<meta name="description" content="{html.escape(meta["lead"])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(meta["lead"])}"><meta property="og:type" content="article"><meta property="og:url" content="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style></head><body><div class="wrap">
<header><a class="logo" href="/"><b>WSStudio</b><small>ダブリューエス スタジオ</small></a><a class="back" href="/blog/">ブログの一覧へ</a></header>
<p class="meta">{html.escape(meta["tag"])}・{meta["date"].replace("-","/")}</p>
<h1>{html.escape(title)}</h1>
{chr(10).join(out)}
<footer>WSStudio(ダブリューエス スタジオ)　<a href="/blog/">ブログの一覧へ</a>　<a href="/">トップへもどる</a></footer>
</div><script data-goatcounter="https://wsstudio-office.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script></body></html>'''
    os.makedirs(os.path.join(d,meta['slug']),exist_ok=True); open(os.path.join(d,meta['slug'],'index.html'),'w',encoding='utf-8').write(page)
    return {"src":"このサイト","title":title,"url":f'/blog/{meta["slug"]}/',"tag":meta['tag'],"lead":meta['lead'],"date":meta['date']}
if __name__=='__main__':
    new=[build(os.path.join(src,f)) for f in sorted(os.listdir(src)) if f.endswith('.md')]
    pj=os.path.join(d,'posts.json'); posts=json.load(open(pj,encoding='utf-8')); have={p['url'] for p in posts}
    add=[n for n in new if n['url'] not in have]
    posts=[n if (n:=next((x for x in new if x['url']==p['url']),None)) else p for p in posts]
    json.dump(add[::-1]+posts,open(pj,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('記事',len(new),'本／一覧に足した',len(add))
