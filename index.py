#!/usr/bin/env python3
"""
しあTube HTML 改造スクリプト

使い方:
    python3 redesign_siatube.py 元のHTML.html [出力.html]

やること:
  1. 設定画面の「プロキシの作り方」ボタンとダイアログを削除
  2. デザインを全面的に変更（CSSを追加して上書き）
  3. 起動時の「最新版で自動上書き」を無効化（無効にしないと
     GitHub上の元デザインでページごと置き換えられてしまいます）
"""
import re
import sys

src_path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
out_path = sys.argv[2] if len(sys.argv) > 2 else "index-redesign.html"

# 自動更新を無効化するか（False にすると元の挙動に戻ります）
DISABLE_AUTO_UPDATE = True

html = open(src_path, encoding="utf-8").read()


def report(name, n):
    print(f"[{'OK' if n else 'NG'}] {name}: {n} 箇所")


# ---------------------------------------------------------------
# 1. プロキシの作り方を削除
# ---------------------------------------------------------------
# 1-a. 「プロキシが設定されていません。／作り方を表示」ボタン
pat_a = re.compile(
    re.escape("_.value.trim()?Q(``,!0):(K(),q(`div`,mm,")
    + r".*?"
    + re.escape("8,hm)])),"),
    re.S,
)
html, n = pat_a.subn("", html, count=1)
report("作り方ボタン削除", n)

# 1-b. 作り方ダイアログ本体（GAS リンクと動画プレビュー）
pat_b = re.compile(
    re.escape(",v.value?(K(),q(`div`,{key:0,class:`proxy-guide-overlay`")
    + r".*?"
    + re.escape("-1)])])):Q(``,!0)")
    + "(?=" + re.escape("])):Q(``,!0)}}") + ")",
    re.S,
)
html, n = pat_b.subn("", html, count=1)
report("作り方ダイアログ削除", n)

# ---------------------------------------------------------------
# 3. 自動更新で上書きされないようにする
# ---------------------------------------------------------------
if DISABLE_AUTO_UPDATE:
    old = "updateAvailable:!!r&&Xm(e,r)<0}"
    n = html.count(old)
    html = html.replace(old, "updateAvailable:!1}")
    report("自動更新の無効化", n)

# ---------------------------------------------------------------
# 2. 新デザイン
# ---------------------------------------------------------------
NEW_CSS = r'''
/* ============ しあTube redesign ============ */
:root{
  --bg-primary:#fbfaf7;--bg-secondary:#f1efe9;
  --text-primary:#1d1b2e;--text-secondary:#6b6880;
  --border-color:#e7e4dc;--hover-bg:#ebe7fb;
  --accent-color:#6d4aff;--accent-dark:#5232d6;--accent-weak:#ff6b8a;
  --link-color:#5b3df0;--link-hover:#6d4aff;
  --subscription-bc-collar:#e7e0ff;
  --normal-color:#1d1b2e;--svg-color:#1d1b2e;--normal-text:#1d1b2e;--normal-back-color:#ffffff;
  --video-meta-bg:#6d4aff0f;--download-button:#ebe7fb;--search-border:#e3dfd3;
  --radius:20px;
  --shadow:0 18px 40px -18px rgba(60,40,140,.35);
  --grad:linear-gradient(135deg,#6d4aff,#ff6b8a);
}
html.dark-mode{
  --bg-primary:#0f0e1a;--bg-secondary:#191830;
  --text-primary:#ececf6;--text-secondary:#9d9bb8;
  --border-color:#25243f;--hover-bg:#23224a;
  --accent-color:#8f7bff;--accent-dark:#7a63ff;
  --link-color:#a99cff;--link-hover:#c3b9ff;
  --subscription-bc-collar:#6d4aff;
  --normal-color:#ececf6;--svg-color:#ececf6;--normal-text:#ececf6;--normal-back-color:#1b1a34;
  --video-meta-bg:#ffffff0d;--download-button:#25244a;--search-border:#312f58;
  --shadow:0 18px 40px -18px rgba(0,0,0,.8);
}
/* 元CSSにあった html.dark-mode の赤い文字色/背景(バグ)を無効化 */
html.dark-mode{color:var(--text-primary)!important;background:var(--bg-primary)!important;outline:0!important}

html{scrollbar-color:color-mix(in srgb,var(--text-secondary) 45%,transparent) transparent}
::selection{background:color-mix(in srgb,var(--accent-color) 35%,transparent)}
body{
  font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic UI","Meiryo",system-ui,sans-serif!important;
  letter-spacing:.01em;line-height:1.7;
  background-image:
    radial-gradient(1100px 480px at 8% -8%,rgba(109,74,255,.12),transparent 60%),
    radial-gradient(900px 420px at 100% 0,rgba(255,107,138,.09),transparent 55%);
  background-attachment:fixed;
}

/* ---- ヘッダー ---- */
.header-wrapper{
  background:color-mix(in srgb,var(--bg-primary) 76%,transparent)!important;
  -webkit-backdrop-filter:blur(16px) saturate(1.5);backdrop-filter:blur(16px) saturate(1.5);
  border-bottom:1px solid color-mix(in srgb,var(--border-color) 70%,transparent)!important;
  box-shadow:none!important;
}
.brand-play-icon{background:var(--grad)!important;border-radius:10px!important;box-shadow:0 6px 16px -4px rgba(109,74,255,.55)}
.brand-name{font-weight:800!important;letter-spacing:-.02em!important;
  background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none!important}
.home-button,.home-button:hover{background:transparent!important}
.search-input{border-radius:999px 0 0 999px!important;background:var(--bg-secondary)!important;border-color:transparent!important;padding-left:18px!important}
.search-input:focus-visible{outline:2px solid var(--accent-color)!important;outline-offset:-2px!important}
.search-button{border-radius:0 999px 999px 0!important;background:var(--bg-secondary)!important;border-color:transparent!important;padding:0 1rem!important}
.search-button:hover{background:var(--hover-bg)!important}
.suggestions-list{border-radius:0 0 20px 20px!important;box-shadow:var(--shadow);overflow:hidden}
.toggle-sidebar-button:hover{border-radius:50%!important}

/* ---- サイドバー ---- */
@media (min-width:790px){
  .sidebar{background:transparent!important;border-right:0!important}
  .sidebar-item{width:auto!important;margin:3px 12px;border-left:0!important;border-radius:14px;transition:background-color .2s,transform .2s}
  .sidebar.compact-mode .sidebar-item{margin:3px 8px}
  .sidebar-item:hover{background:var(--hover-bg)!important;transform:translateX(2px)}
  .sidebar.compact-mode .sidebar-item:hover{transform:none}
  .sidebar-item.active,.sidebar.compact-mode .sidebar-item.active{
    background:color-mix(in srgb,var(--accent-color) 15%,transparent)!important;
    color:var(--accent-color)!important;border-bottom:0!important}
}
@media (max-width:789px){
  .sidebar,.sidebar.hidden-mode,.sidebar.hidden-mode.is-open{
    background:color-mix(in srgb,var(--bg-primary) 86%,transparent)!important;
    -webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}
  .sidebar-item.active{color:var(--accent-color)!important}
}

/* ---- ホーム: カテゴリ ---- */
.category-nav{background:transparent!important}
.category-nav button{border-radius:999px!important;padding:.55rem 1.4rem!important;background:var(--bg-secondary)!important;
  font-weight:600!important;transition:transform .2s,box-shadow .2s,background-color .2s}
.category-nav button:hover{transform:translateY(-2px);background:var(--hover-bg)!important}
.category-nav button.active{background:var(--grad)!important;color:#fff!important;box-shadow:0 10px 22px -8px rgba(109,74,255,.65)}
main{background:transparent!important}

/* ---- 動画カード ---- */
.video-list{gap:1.7rem!important}
.video-item{
  border-radius:var(--radius)!important;overflow:hidden;
  border:1px solid var(--border-color)!important;
  background:color-mix(in srgb,var(--bg-secondary) 55%,var(--bg-primary))!important;
  box-shadow:none!important;
  transition:transform .28s cubic-bezier(.2,.8,.2,1),box-shadow .28s,border-color .28s!important;
}
.video-item:hover{transform:translateY(-6px)!important;box-shadow:var(--shadow)!important;
  border-color:color-mix(in srgb,var(--accent-color) 45%,var(--border-color))!important}
.video-item .thumbnail-wrapper img{transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.video-item:hover .thumbnail-wrapper img{transform:scale(1.06)}
.thumbnail-wrapper:after{border-radius:8px!important;background:rgba(15,14,26,.72)!important;
  -webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);padding:3px 8px!important}
.info h3{font-weight:700!important;letter-spacing:-.005em}
.channel-icon{box-shadow:0 0 0 2px color-mix(in srgb,var(--accent-color) 40%,transparent)}
.channel-icon-large{border:3px solid transparent!important;background:linear-gradient(var(--bg-primary),var(--bg-primary)) padding-box,var(--grad) border-box}

/* ---- 再生ページ ---- */
.player-surface{border-radius:22px!important;box-shadow:0 30px 70px -30px rgba(40,20,120,.6)}
.video-title{letter-spacing:-.01em}
.subscribe-btn{border-radius:999px!important;padding:.55rem 1.3rem!important;font-weight:700;transition:transform .2s,box-shadow .2s}
.subscribe-btn:hover{transform:translateY(-1px)}
.subscribe-btn.subscribed{background:var(--grad)!important;border-color:transparent!important;color:#fff!important}
.custom-dropdown,#mainvideo-likeCount,.add-playlist-btn,.download-main-btn{border-radius:999px!important}
.main-content>div[style*="video-meta-bg"]{border-radius:20px!important;padding:14px 16px 6px!important}
.thumb-wrapper,.thumb-img{border-radius:14px!important}
.related-item{transition:transform .2s}
.related-item:hover{transform:translateX(3px)}
.playlist-section.type-watch{border-radius:20px!important}
.comments-heading select{border-radius:999px!important;padding:6px 14px!important}
.comment-author-icon{box-shadow:0 0 0 2px color-mix(in srgb,var(--accent-color) 30%,transparent)}
.retry-btn,.reload-btn,.load-more-btn{border-radius:999px!important}

/* ---- プレイヤー操作 ---- */
.timeline-played,.timeline-thumb{background:var(--accent-color)!important}
.player-settings-content input[type=checkbox]:checked{background:var(--accent-color)!important}
.captions-button.active:before{background:var(--accent-color)!important}
.player-settings-menu{border-radius:18px!important}

/* ---- 設定パネル ---- */
.settings-modal-overlay{-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
@media (min-width:769px){.settings-modal{border-radius:0 26px 26px 0!important;border-right:0!important;box-shadow:0 0 60px -10px rgba(20,10,80,.45)!important}}
.settings-section{border-radius:18px!important;border-color:transparent!important;
  background:color-mix(in srgb,var(--bg-secondary) 80%,transparent)!important}
.settings-modal-header{border-bottom-color:transparent!important}
.proxy-url-input{border-radius:12px!important}

/* ---- チャンネル/ライブラリ ---- */
.about-card,.featured-card{border-radius:24px!important}
.playlist-card .pl-thumb,.detail-thumb{border-radius:18px!important}
.create-btn{border-radius:999px!important}

/* ---- フッター ---- */
.footer{background:transparent!important;border-top:1px solid var(--border-color)!important}
.footer a{font-weight:600}

@media (prefers-reduced-motion:reduce){
  .video-item,.video-item img,.category-nav button,.sidebar-item,.related-item{transition:none!important;transform:none!important}
}
'''

head_add = (
    '<meta name="theme-color" content="#6d4aff" />\n'
    "<style id=\"siatube-redesign\">" + NEW_CSS + "</style>\n"
)
n = html.count("</head>")
html = html.replace("</head>", head_add + "  </head>", 1)
report("デザインCSS挿入", min(n, 1))

open(out_path, "w", encoding="utf-8").write(html)
print(f"\n出力: {out_path}")
