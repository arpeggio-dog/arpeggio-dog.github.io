#!/usr/bin/env python3
"""index.html の各セクションから個別ページ（/indigo/ など）を作るスクリプト。

index.html の内容（価格・診療時間など）を変えたら、このスクリプトを実行し直すと
個別ページにも反映されます:  python3 tools/build_pages.py
個別ページは Google 広告のサイトリンクのリンク先として使っています。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://arpeggio-dog.github.io"
src = (ROOT / "index.html").read_text(encoding="utf-8")

PAGES = [
    {
        "slug": "indigo", "anchor": "shop", "sections": ["shop", "access"],
        "nav": "藍染ウェア", "h1": "阿波藍のドッグウェア",
        "title": "阿波藍のドッグウェア ARPEGGIO indigo｜ARPEGGIO（アルペジオ）徳島・上板町",
        "desc": "徳島の伝統工芸「阿波藍」で職人が一枚ずつ手染めする、世界に一着のドッグウェア。ドッグシャツ¥8,800〜、ドッグパーカー¥12,000〜。上板町のドッグカフェ ARPEGGIOで店頭オーダー受付中。",
        "lead": "上板町の藍染工房「WATANABE'S」と仕立てる、世界に一着のオリジナルウェア。",
        "image": "indigo-shirts-portrait.webp",
    },
    {
        "slug": "betty-smith", "anchor": "betty", "sections": ["betty", "access"],
        "nav": "Betty Smith", "h1": "Betty Smith",
        "title": "Betty Smith（ベティスミス）愛犬とお揃いのデニムウェア｜ARPEGGIO（アルペジオ）徳島・上板町",
        "desc": "岡山・児島のデニムブランド Betty Smith（ベティスミス）。愛犬と飼い主さまがお揃いで着られるウェアや、愛犬用のデニムサロペット・スカート、ロゴTシャツを、徳島県上板町のドッグカフェ ARPEGGIOの店頭でご覧いただけます。",
        "lead": "岡山・児島のデニムブランド「ベティスミス」。愛犬とお揃いで着られるウェアを店頭でご紹介しています。",
        "image": "betty-denim-shop.jpg",
    },
    {
        "slug": "clinic", "anchor": "clinic", "sections": ["clinic", "access"],
        "nav": "動物病院", "h1": "併設の動物病院",
        "title": "動物病院（毎週日曜診療）｜ARPEGGIO（アルペジオ）徳島・上板町",
        "desc": "ドッグカフェ ARPEGGIOの店内に併設の動物病院。毎週日曜10:00〜17:00、健康診断・ワクチン接種など。ご予約は不要で、当日、来た順に受け付けています。",
        "lead": "アルペジオの店内には、動物病院「ARPEGGIO ANIMAL CARE CLINIC」を併設しています。診療は毎週日曜日の10:00〜17:00で、健康診断やワクチン接種など、簡単な診察に対応しています。大がかりな診療が必要な場合は、専門の獣医師をご案内します。ご予約は不要で、当日、来た順に受け付けていますので、カフェやお買い物のついでに、愛犬の健康のことも気軽にご相談ください。なお、動物病院の診療時間はカフェの営業時間（11:00〜17:00）とは異なります。",
        # 個別ページでは、上の案内文と重なるセクション冒頭の一文を外す（トップページはそのまま）
        "remove": ['<p class="center-lead">アルペジオの店内には動物病院を併設しています。カフェやお買い物のついでに、愛犬の健康のことも気軽にご相談ください。</p>'],
        "image": "oxygen.jpg",
    },
    {
        "slug": "photo", "anchor": "photo", "sections": ["photo", "access"],
        "nav": "フォトスペース", "h1": "季節のフォトスペース",
        "title": "季節のフォトスペース｜ARPEGGIO（アルペジオ）徳島・上板町のドッグカフェ",
        "desc": "季節ごとにテーマが変わる、ARPEGGIOのフォトスペース。春のお花、夏のひまわり、秋のハロウィン、冬のクリスマスやお正月。どなたでも無料でご利用いただけます。",
        "lead": "季節ごとにテーマが変わります。どなたでも無料でご利用いただけます。",
        "image": "ps-autumn-5.jpg",
    },
    {
        "slug": "cafe", "anchor": "cafe", "sections": ["cafe", "concept", "access"],
        "nav": "カフェ", "h1": "カフェ",
        "title": "カフェメニュー・店内のご案内｜ARPEGGIO（アルペジオ）徳島・上板町のドッグカフェ",
        "desc": "コーヒー、すだちソーダ、ソフトクリーム。店内すべて愛犬と同伴OKのバリアフリーなドッグカフェです。酸素ボックスや季節のフォトスペースも。徳島県上板町。",
        "lead": "店内すべて愛犬と同伴OK。犬を飼っていない方も、どうぞ気軽にお立ち寄りください。",
        "image": "interior-cafe.webp",
    },
    {
        "slug": "rules", "anchor": "rules", "sections": ["rules", "access"],
        "nav": "ご来店の方へ", "h1": "ご来店の方へ",
        "title": "愛犬とのご来店ルール｜ARPEGGIO（アルペジオ）徳島・上板町のドッグカフェ",
        "desc": "ARPEGGIOへ愛犬とご来店いただく際のお願い。ワクチン接種証明のご提示、おむつ（マナーパンツ・マナーベルト）の着用、小型の室内犬に限らせていただいております。",
        "lead": "初めての方は、ご来店前にご確認ください。",
        "csp": True,  # 読み込み先の制限を試しに入れているページ
        "image": "interior-cafe.webp",
    },
    {
        "slug": "access", "anchor": "access", "sections": ["access"],
        "nav": "アクセス", "h1": "アクセス・営業時間",
        "title": "アクセス・営業時間｜ARPEGGIO（アルペジオ）徳島・上板町のドッグカフェ",
        "desc": "ARPEGGIO（アルペジオ）徳島県板野郡上板町椎本字椎ノ宮231-1。県道34号沿い、イオンタウン上板のすぐ北。営業11:00〜17:00、火・水・木定休、駐車場約10台。",
        "lead": "11:00〜17:00（火・水・木 定休）。イオンタウン上板のすぐ北です。",
        "intro": "ARPEGGIO（アルペジオ）は、徳島県板野郡上板町椎本字椎ノ宮231-1にあるカフェ＆ショップです。県道34号（石井引田線）沿い、イオンタウン上板のすぐ北にあります。営業時間は11:00〜17:00、定休日は火曜日・水曜日・木曜日です。駐車場は約10台分をご用意しています。店内はすべて愛犬と同伴でき、わんちゃん連れでない方もご利用いただけます。お問い合わせはお電話（088-661-3377）へどうぞ。臨時休業や営業日の変更は、公式Instagramの営業カレンダーでお知らせしています。",
        "image": "map.jpg",
    },
]
PAGE_BY_ANCHOR = {p["anchor"]: p for p in PAGES}

# 読み込み先の制限（Content-Security-Policy）。GitHub Pagesではヘッダーを変えられないため meta で指定する。
# まず "csp": True を付けたページだけに入れて様子を見る（Google広告のタグ・Googleフォント・Googleフォームへの送信を許可）。
CSP = ("default-src 'self'; "
       "script-src 'self' 'unsafe-inline' https://www.googletagmanager.com https://www.googleadservices.com https://*.doubleclick.net https://www.google.com; "
       "connect-src 'self' https://docs.google.com https://*.google.com https://www.google.co.jp https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com https://*.doubleclick.net https://www.googleadservices.com https://pagead2.googlesyndication.com; "
       "img-src 'self' data: https://*.google.com https://www.google.co.jp https://*.doubleclick.net https://www.googletagmanager.com https://www.googleadservices.com https://pagead2.googlesyndication.com; "
       "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src 'self' https://fonts.gstatic.com; "
       "frame-src https://www.googletagmanager.com https://*.doubleclick.net; "
       "media-src 'self'; form-action 'self' https://docs.google.com; base-uri 'self'; object-src 'none'; upgrade-insecure-requests")
CSP_META = '<meta http-equiv="Content-Security-Policy" content="%s">\n' % CSP


def section(sid):
    m = re.search(r'<section id="%s"[^>]*>.*?</section>' % sid, src, re.S)
    if not m:
        raise SystemExit("section not found: " + sid)
    return m.group(0)


def between(start, end):
    i = src.index(start)
    return src[i:src.index(end, i) + len(end)]


def fix_links(html, on_page):
    def repl(m):
        a = m.group(1)
        if a in on_page:
            return 'href="#%s"' % a
        if a in ("top", "main-content"):
            return 'href="/"'
        if a in PAGE_BY_ANCHOR:
            return 'href="/%s/"' % PAGE_BY_ANCHOR[a]["slug"]
        return 'href="/#%s"' % a
    html = re.sub(r'href="#([\w-]+)"', repl, html)
    html = re.sub(r'(src|href)="(images|styles|scripts)/', r'\1="/\2/', html)
    html = re.sub(r'(<p class="label">)\d\d / ', r'\1', html)  # 「03 / 」などの通し番号を外す
    return html


head_common = between('<link rel="icon"', '</script>\n</head>')[: -len('\n</head>')]
# トップページ専用の「ページビュー」コンバージョン計測は、個別ページには入れない（計測の数え方を変えないため）
head_common = re.sub(r'\n?<!-- Event snippet for ページビュー conversion page -->\s*<script>.*?</script>\n?', '\n', head_common, flags=re.S).rstrip('\n')
header = between("<header>", "</header>")
footer = between("<footer>", "</footer>")
mobile = between('<div class="mobile-actions"', "</div>")

for p in PAGES:
    on_page = set(p["sections"])
    url = "%s/%s/" % (SITE, p["slug"])
    nav = fix_links(header, on_page)
    nav = nav.replace('aria-label="ページ内メニュー"', 'aria-label="メニュー"')
    nav = nav.replace('href="#%s"' % p["anchor"], 'href="#%s" aria-current="page"' % p["anchor"], 1)
    body = "\n\n".join(fix_links(section(s), on_page) for s in p["sections"])
    for frag in p.get("remove", []):
        if frag not in body:
            raise SystemExit("remove target not found: " + p["slug"])
        body = body.replace(frag, "", 1)
    intro = ('\n      <p class="lead">%s</p>' % p["intro"]) if p.get("intro") else ""
    breadcrumb_ld = (
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"ARPEGGIO","item":"%s/"},'
        '{"@type":"ListItem","position":2,"name":"%s","item":"%s"}]}' % (SITE, p["h1"], url)
    )
    html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{CSP_META if p.get("csp") else ""}<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="ARPEGGIO">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:image" content="{SITE}/images/{p["image"]}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@ARPEGGIO_dog">
<script type="application/ld+json">{breadcrumb_ld}</script>
{fix_links(head_common, on_page)}
</head>
<body class="subpage">
<a class="skip-link" href="#main-content">本文へ移動</a>
{nav}
<main id="top">
  <div class="page-intro" id="main-content" tabindex="-1">
    <div class="wrap">
      <div class="breadcrumb" role="navigation" aria-label="現在地"><ol><li><a href="/">ARPEGGIO</a></li><li aria-current="page">{p["nav"]}</li></ol></div>
      <p class="label">ARPEGGIO — Kamiita, Tokushima</p>
      <h1>{p["h1"]}</h1>
      <p class="lead">{p["lead"]}</p>{intro}
    </div>
  </div>

{body}

  <div class="page-back"><div class="wrap"><a class="text-link" href="/">ARPEGGIOのトップページへ <span aria-hidden="true">↗</span></a></div></div>
</main>
{fix_links(footer, on_page)}
{fix_links(mobile, on_page)}
<script src="/scripts/main.js?v=20261113-finish" defer></script>
</body>
</html>
"""
    out = ROOT / p["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))

# お問い合わせの完了ページ（/thanks/）
# Google広告のコンバージョン（成果）はこのページでだけ数える。
# 検索結果には出さない（noindex）・サイトマップにも入れない。
# フォームから送信した直後だけ数える（URLを直接開いた場合は数えない）。
THANKS_LABEL = "Skd8CKvRxJEdEPrlp_JE"  # Google広告のコンバージョンラベル（お問い合わせ完了）
thanks_html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>お問い合わせありがとうございました｜ARPEGGIO（アルペジオ）</title>
<meta name="robots" content="noindex, nofollow">
{fix_links(head_common, set())}
<script>
  /* コンバージョン計測：お問い合わせフォームから送信した直後の1回だけ数える */
  (function () {{
    var sent = false;
    try {{ sent = sessionStorage.getItem('arpeggio-form-sent') === '1'; sessionStorage.removeItem('arpeggio-form-sent'); }} catch (e) {{}}
    if (sent && typeof gtag === 'function') {{
      gtag('event', 'conversion', {{ send_to: 'AW-18493338362/{THANKS_LABEL}', value: 1.0, currency: 'JPY' }});
    }}
  }})();
</script>
</head>
<body class="subpage">
<a class="skip-link" href="#main-content">本文へ移動</a>
{fix_links(header, set()).replace('aria-label="ページ内メニュー"', 'aria-label="メニュー"')}
<main id="top">
  <div class="page-intro" id="main-content" tabindex="-1">
    <div class="wrap">
      <p class="label">Thank you</p>
      <h1>お問い合わせ<br>ありがとうございました。</h1>
      <p class="lead">内容を確認のうえ、店長よりご返信いたします。<br>数日たっても返信がない場合は、お手数ですがお電話（<a href="tel:0886613377">088-661-3377</a>）でご連絡ください。</p>
    </div>
  </div>
  <div class="page-back"><div class="wrap"><a class="btn btn-solid" href="/">トップページへ戻る <span aria-hidden="true">→</span></a></div></div>
</main>
{fix_links(footer, set())}
{fix_links(mobile, set())}
<script src="/scripts/main.js?v=20261113-finish" defer></script>
</body>
</html>
"""
(ROOT / "thanks").mkdir(exist_ok=True)
(ROOT / "thanks" / "index.html").write_text(thanks_html, encoding="utf-8")
print("wrote thanks/index.html")

# プライバシーポリシー（/privacy/）
# 文面は 2026-12-15 に店長が確認したもの。変えるときは店長の確認を取ってから。
PRIVACY_BODY = """  <section class="policy-section">
    <div class="wrap policy">
      <p>HR株式会社（以下「当社」）が運営するカフェ＆ショップ「ARPEGGIO（アルペジオ）」および本ウェブサイト（以下「本サイト」）では、お客様の個人情報を次のとおり取り扱います。</p>

      <h2>1. 取得する情報</h2>
      <p>本サイトのお問い合わせフォームから、お名前、媒体・会社名、メールアドレス、電話番号、ご用件、お問い合わせ内容をお預かりします。</p>

      <h2>2. 利用目的</h2>
      <p>お預かりした情報は、次の目的にのみ使用します。</p>
      <ul>
        <li>お問い合わせへのご返信</li>
        <li>取材・出演・コラボレーションなどのご相談の日程や内容の調整</li>
      </ul>

      <h2>3. 第三者への提供</h2>
      <p>法令にもとづく場合を除き、ご本人の同意なく第三者に提供することはありません。</p>

      <h2>4. 管理の方法</h2>
      <p>お問い合わせの内容は、Googleのサービス（Googleフォーム）を使って受け付け、関係者だけが見られる状態で管理します。</p>

      <h2>5. アクセス解析と広告について</h2>
      <p>本サイトでは、広告の効果を測るためにGoogle広告のタグ（Cookieなどの技術）を使用しています。これにより、本サイトの閲覧状況や広告をご覧になったかどうかなどの情報が、個人を特定しない形でGoogleに送られることがあります。Cookieはお使いのブラウザーの設定で無効にできます。Googleによる情報の取り扱いは、<a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Googleのプライバシーポリシー</a>をご覧ください。</p>

      <h2>6. オンラインショップについて</h2>
      <p>オンラインショップ（BASE）でのご注文に関する個人情報の取り扱いは、<a href="https://arpeggio.official.ec/privacy" target="_blank" rel="noopener noreferrer">ショップ内のプライバシーポリシー</a>をご覧ください。</p>

      <h2>7. 開示・訂正・削除のご請求とお問い合わせ</h2>
      <p>ご自身の情報の確認・訂正・削除をご希望の場合や、本ポリシーについてのお問い合わせは、下記までご連絡ください。</p>
      <p>ARPEGGIO（アルペジオ）<br>〒771-1343 徳島県板野郡上板町椎本字椎ノ宮231-1<br>電話 <a href="tel:0886613377">088-661-3377</a></p>

      <h2>8. 改定</h2>
      <p>本ポリシーの内容は、必要に応じて変更することがあります。変更後の内容は本ページに掲載した時点から適用します。</p>

      <p class="policy-date">制定日：2026年12月15日</p>
    </div>
  </section>"""
PRIVACY_URL = SITE + "/privacy/"
PRIVACY_DESC = "ARPEGGIO（アルペジオ）のプライバシーポリシー。お問い合わせフォームでお預かりする個人情報の利用目的、第三者への提供、Google広告のタグの使用などについて。"
privacy_ld = ('{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"ARPEGGIO","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"プライバシーポリシー","item":"%s"}]}' % (SITE, PRIVACY_URL))
privacy_html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>プライバシーポリシー｜ARPEGGIO（アルペジオ）</title>
<meta name="description" content="{PRIVACY_DESC}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="ARPEGGIO">
<meta property="og:title" content="プライバシーポリシー｜ARPEGGIO（アルペジオ）">
<meta property="og:description" content="{PRIVACY_DESC}">
<meta property="og:url" content="{PRIVACY_URL}">
<link rel="canonical" href="{PRIVACY_URL}">
<meta property="og:locale" content="ja_JP">
<script type="application/ld+json">{privacy_ld}</script>
{fix_links(head_common, set())}
</head>
<body class="subpage">
<a class="skip-link" href="#main-content">本文へ移動</a>
{fix_links(header, set()).replace('aria-label="ページ内メニュー"', 'aria-label="メニュー"')}
<main id="top">
  <div class="page-intro" id="main-content" tabindex="-1">
    <div class="wrap">
      <div class="breadcrumb" role="navigation" aria-label="現在地"><ol><li><a href="/">ARPEGGIO</a></li><li aria-current="page">プライバシーポリシー</li></ol></div>
      <p class="label">Privacy policy</p>
      <h1>プライバシーポリシー</h1>
    </div>
  </div>

{PRIVACY_BODY}

  <div class="page-back"><div class="wrap"><a class="text-link" href="/">ARPEGGIOのトップページへ <span aria-hidden="true">↗</span></a></div></div>
</main>
{fix_links(footer, set())}
{fix_links(mobile, set())}
<script src="/scripts/main.js?v=20261113-finish" defer></script>
</body>
</html>
"""
(ROOT / "privacy").mkdir(exist_ok=True)
(ROOT / "privacy" / "index.html").write_text(privacy_html, encoding="utf-8")
print("wrote privacy/index.html")

# sitemap
urls =[SITE + "/"] + ["%s/%s/" % (SITE, p["slug"]) for p in PAGES]
# 手作業で制作する人物紹介・リンクページもサイトマップに残す。
for manual_slug in ("privacy", "raiki", "links", "arpeggio-indigo", "arpeggio-indigo/en"):
    if (ROOT / manual_slug / "index.html").exists():
        urls.append(SITE + "/" + manual_slug + "/")
# ARPEGGIO indigo（独立したブランドサイト）の個別ページ
for page in ("arpeggio-indigo/collection.html", "arpeggio-indigo/press.html",
             "arpeggio-indigo/en/collection.html", "arpeggio-indigo/en/press.html"):
    if (ROOT / page).exists():
        urls.append(SITE + "/" + page)
lastmod = __import__("datetime").date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{lastmod}</lastmod>",
           f"    <changefreq>{'weekly' if u == SITE + '/' else 'monthly'}</changefreq>", "  </url>"]
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
print("wrote sitemap.xml")
