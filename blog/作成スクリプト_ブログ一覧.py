# WSStudio ホームページ ブログ一覧を posts.json から作る(新しい記事は posts.json の先頭に足す)
import json, html, os
d=os.path.dirname(os.path.abspath(__file__))
posts=json.load(open(os.path.join(d,'posts.json'),encoding='utf-8'))
cards=''.join(f'''<a class="card" href="{html.escape(p['url'])}" {'' if p['url'].startswith('/') else 'target="_blank" rel="noopener"'}><span class="src">{html.escape(p['src'])}・{html.escape(p['tag'])}</span><b>{html.escape(p['title'])}</b><span class="lead">{html.escape(p['lead'])}</span></a>''' for p in posts)
page=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ブログ・制作のこと｜WSStudio(ダブリューエス スタジオ)</title>
<meta name="description" content="WSStudioの制作の記録。結婚式の余興ゲーム、漫画背景の3D素材、事務をAIに任せる仕組み、VTuberの記念日グッズのことを書いています。">
<link rel="canonical" href="https://wsstudio-office.github.io/blog/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>
:root{{--bg:#fdfcf8;--ink:#3e3a3c;--sub:#7d7478;--mintd:#5f9c86;--line:#e9e1d6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Maru Gothic",sans-serif;font-weight:500;line-height:1.9;word-break:auto-phrase;font-feature-settings:"palt"}}
.wrap{{max-width:860px;margin:0 auto;padding:0 24px}}
header{{display:flex;justify-content:space-between;align-items:center;padding:22px 0}}
.logo{{text-decoration:none;color:var(--ink)}}.logo b{{font-weight:900;font-size:22px;display:block;line-height:1.1}}.logo small{{font-size:10.5px;color:var(--sub);letter-spacing:.1em}}
header a.back{{font-size:14px;color:var(--ink);font-weight:700;text-decoration:none}}
h1{{font-size:30px;font-weight:900;margin:28px 0 6px}}.intro{{color:var(--sub);margin:0 0 28px}}
.card{{display:block;text-decoration:none;color:var(--ink);border-top:1px solid var(--line);padding:20px 4px}}
.card:hover b{{color:var(--mintd)}}.src{{display:block;font-size:12px;color:var(--mintd);font-weight:700}}
.card b{{display:block;font-size:18px;font-weight:700;line-height:1.6;margin:2px 0 4px}}.lead{{font-size:14px;color:var(--sub)}}
footer{{border-top:1px solid var(--line);margin-top:20px;padding:24px 0 40px;font-size:13px;color:var(--sub)}}
</style></head><body><div class="wrap">
<header><a class="logo" href="/"><b>WSStudio</b><small>ダブリューエス スタジオ</small></a><a class="back" href="/">トップへ</a></header>
<h1>ブログ・制作のこと</h1>
<p class="intro">作りながら考えたこと、迷ったことを書いています。このサイトの記事のほか、ココナラのブログとnoteにも置いています。</p>
{cards}
<footer>WSStudio(ダブリューエス スタジオ)　<a href="/" style="color:var(--mintd)">トップへもどる</a></footer>
</div><script data-goatcounter="https://wsstudio-office.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script></body></html>'''
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(page)
print(len(posts),'件')
