# Builds the LumiLine website. Edit DOMAIN / EMAIL / APP_STORE_URL, then run: python3 build.py
import os
DOMAIN='kunalvmore.github.io/LumiLine'   # GitHub Pages. Change to your own domain later
EMAIL='mkunal065@gmail.com'           # support email
APP_ID='6849610210'                   # App Store Connect › App Information › Apple ID
APP_STORE_URL=f'https://apps.apple.com/app/id{APP_ID}'
OUT=os.path.dirname(os.path.abspath(__file__))

def ic(d,cls=''):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{d}</svg>'
I={'mic':'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
 'eye':'<circle cx="12" cy="12" r="3"/><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/>',
 'check':'<path d="M5 12l5 5 9-10"/>','dash':'<path d="M6 12h12"/>',
 'auto':'<path d="M4 15a8 8 0 1 1 16 0"/><path d="M12 15l4-5"/>',
 'manual':'<path d="M8 9l4-4 4 4M8 15l4 4 4-4M12 5v14"/>',
 'frame':'<rect x="7" y="3" width="10" height="18" rx="2.5"/><rect x="2" y="7.5" width="5" height="9" rx="1.5"/>',
 'scan':'<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M8 10h8M8 14h5"/>',
 'cue':'<path d="M8 4H5v16h3M16 4h3v16h-3"/><path d="M9 12h6"/>',
 'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'phone':'<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>'}
BARS='<span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>'
LOGO='<a class="logo" href="index.html" aria-label="LumiLine home"><span class="logo-mark" aria-hidden="true"><span></span></span><span translate="no">LumiLine</span></a>'
def store(label='Download on the App Store',small=False):
    # PLACEHOLDER: swap for Apple's official "Download on the App Store" badge once live.
    return f'<a class="btn{" small" if small else ""}" href="{APP_STORE_URL}">{ic(I["phone"])}{label}</a>'
def ph(label,what,size=''):
    return f'<!-- PLACEHOLDER: {what} --><div class="ph" role="img" aria-label="Image coming soon: {what}"><b>{label}</b><span>{what}</span>{f"<small>{size}</small>" if size else ""}</div>'
# Real app screenshots (assets/img). A description not listed here keeps its placeholder.
SHOTS={'Script editor: a script with [cues], read time at the bottom, Record button':('shot-editor.jpg','The script editor with a coffee script, cue labels in brackets and a Record button'),
 'Take review: score ring 78, three fact tiles, quick fixes with Play at':('shot-review.jpg','A take review: score 80, Good take, three fact tiles and the take video'),
 'Script editor with a pasted script':('shot-home.jpg','The start screen: New script, Paste, or practise with a sample'),
 'Take review with a quick fix highlighted':('shot-fixes.jpg','Three quick fixes with Play at buttons, and the line to practise'),
 # Record screens: real app screenshots with the camera picture replaced by an illustrative photo.
 'Record screen on iPhone: script under the camera, record button':('rec-ready.jpg','The record screen: the script in a card under the camera, ready to record'),
 'Record screen mid-take, timer running':('rec-live.jpg','Recording: the script under the camera and the timer running'),
 'Record screen in Lens view: 2–3 words in a narrow card under the camera':('rec-lens.jpg','Lens view: a few words in a small card right under the camera')}
def phone_shot(what,s):
    if what in SHOTS:
        f,alt=SHOTS[what]
        load='eager' if s>=.8 else 'lazy'   # the hero phones are above the fold
        inner=f'<img class="scr" src="assets/img/{f}" alt="{alt}" width="591" height="1280" loading="{load}" decoding="async">'
    else:
        inner=ph("SCREENSHOT",what,"1179×2556")
    return f'<div class="phone" style="--s:{s}"><div class="island"></div><div class="screen">{inner}</div></div>'
def live_phone(s):
    return f'''<div class="phone live" style="--s:{s}" aria-hidden="true"><div class="island"></div><div class="screen"><div class="face"></div><div class="body"></div>
<div class="hug" data-hug><span class="s">Nobody feels ready.</span><span class="b"><span>Start</span> <span>anyway.</span></span><span class="n">One step today.</span></div>
<div class="pill" data-status>{BARS}<span class="st">Following your voice</span></div><div class="rec"></div></div></div>'''
RING='<svg class="ring" viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="24" fill="none" stroke="#24242A" stroke-width="7"/><circle class="arc" cx="30" cy="30" r="24" fill="none" stroke="#FFB238" stroke-width="7" stroke-linecap="round" stroke-dasharray="151" stroke-dashoffset="33" transform="rotate(-90 30 30)"/><text x="30" y="36" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="17" fill="#F5F1E8">78</text></svg>'

def head(title,desc,path=''):
    url=f'https://{DOMAIN}/{path}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A0A0B">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://{DOMAIN}/assets/img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="LumiLine: Read a script. Sound like you didn’t.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/styles.css">
<script src="assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="navwrap"><header class="site-header"><div class="wrap">{LOGO}
<nav class="nav" id="nav" aria-label="Main"><a href="index.html#features">Features</a><a href="index.html#how">How it works</a><a href="index.html#devices">iPad &amp; Duo</a><a href="index.html#pricing">Pricing</a><a href="index.html#faq">FAQ</a><a href="support.html">Support</a></nav>
<div class="header-actions">{store("Get the app",True)}<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ic(I["menu"])}</button></div>
</div></header></div>
'''
FOOT=f'''<footer class="site-footer"><div class="wrap"><div class="cols">
<div class="brand">{LOGO}<p class="muted" style="font-size:14px;max-width:300px">The teleprompter that listens. Made for iPhone and iPad.</p>{store()}</div>
<div class="links">
<div><h2>Product</h2><ul><li><a href="index.html#features">Features</a></li><li><a href="index.html#how">How it works</a></li><li><a href="index.html#devices">iPad and iPhone Duo</a></li><li><a href="index.html#pricing">Pricing</a></li><li><a href="index.html#faq">FAQ</a></li></ul></div>
<div><h2>Help</h2><ul><li><a href="support.html">Support</a></li><li><a href="mailto:{EMAIL}">Contact</a></li></ul></div>
<div><h2>Legal</h2><ul><li><a href="privacy.html">Privacy policy</a></li><li><a href="terms.html">Terms of use</a></li></ul></div>
</div></div>
<div class="legal"><span>© 2026 <span translate="no">LumiLine</span>.</span><span>iPhone, iPad and App Store are trademarks of Apple Inc.</span></div></div></footer>
</body>
</html>
'''
def ticks(items):
    return '<ul class="ticks">'+''.join(f'<li{" class=off" if off else ""}>{ic(I["dash" if off else "check"])}<span>{t}</span></li>' for t,off in items)+'</ul>'
def H(a,b,lead='',center=False,tag='h2'):
    return f'<div class="section-head reveal{" center" if center else ""}"><{tag} class="serif">{a} <span class="it">{b}</span></{tag}>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'

FAQ=[('Do I need an account?','No. Download the app and start recording. There’s nothing to sign up for.'),
     ('Does my video or voice get uploaded?','No. Speech recognition, the fluff check and your takes all stay on your device. LumiLine has no servers that see them.'),
     ('Does voice follow work with my accent?','It uses Apple’s speech recognition on your device, with English (India, US, UK and Australia) to choose from. In a noisy room, switch to Auto or Manual scroll.'),
     ('What do I get for free?','One full take with the fluff check, using any scroll mode. Pro unlocks unlimited takes, saving and sharing.'),
     ('Can I cancel the free trial?','Yes, any time in Settings › your name › Subscriptions. Cancel at least 24 hours before the 3 days end and you aren’t charged.'),
     ('Which devices does it work on?','iPhone and iPad running iOS 26 or iPadOS 26 or later. On iPhone Duo it uses both displays, with Desk mode when it’s half-open.')]

# ------------------------------------------------------------------ home
review=f'''<div class="review" aria-hidden="true" data-count><div class="top">{RING.replace('class="ring"','class="ring" style="width:70px;height:70px"')}<div><strong>Good take</strong><span class="muted" style="font-size:14px">Take 3 · 0:44</span></div></div>
<div class="facts"><div><b class="num">2</b><span>fillers</span></div><div><b class="num">94%</b><span>of script</span></div><div><b class="num">1</b><span>long pause</span></div></div>
<div class="fix"><span class="n">1</span><span>Drop the “um” before “Number one”</span><span class="play">▶ Play at 0:12</span></div></div>'''
chapters=[('mic','Hit record','3, 2, 1, and the script keeps up.','Hit record, a 3-2-1 countdown, then the script moves on line by line.'),
          ('eye','Lens view','Read with your eyes on the lens.','Lens view: three words in a small card right under the camera.'),
          ('check','Fluff check','Score, fixes, and Play at.','The take review: a score of 80, then the quick fixes and Practise this line.'),
          ('auto','Auto &amp; Manual','Scroll without your voice.','Manual with the line-number rail, then Auto at a set speed.')]
AT=['0','8.9','11.1','15.6']  # chapter start times in the demo film (seconds)
tabs=''.join(f'<button class="tab" type="button" data-at="{AT[i]}" aria-controls="demo-video" aria-pressed="{"true" if i==0 else "false"}"><span class="ic">{ic(I[k])}</span><span><strong>{t}</strong><span class="d">{d}</span></span></button>' for i,(k,t,d,_) in enumerate(chapters))
panels='<video id="demo-video" muted loop playsinline preload="metadata" poster="assets/demo-poster.jpg" aria-label="LumiLine demo: hit record and a 3-2-1 countdown, the script keeps up line by line, Lens view keeps three words under the camera, the take review shows a score and the line to fix, then Manual and Auto scrolling."><source src="assets/demo.mp4" type="video/mp4"></video><button class="vid-toggle" type="button" aria-controls="demo-video" aria-label="Pause demo">❚❚</button>'
steps=[('1','Write, paste or scan','Bring the script you have, or point your camera at a page.','Script editor with a pasted script'),
       ('2','Record','Read to the lens. Voice, Auto or Manual keeps up with you.','Record screen mid-take, timer running'),
       ('3','Fix one line','See what tripped you up and re-record just that line.','Take review with a quick fix highlighted')]
cmp=[('Scrolls at your speaking pace','Fixed speed you set','Follows your voice'),('Waits when you pause or ad-lib','Keeps scrolling','Waits for you'),
     ('Where the words sit','Middle of the screen','Right under the camera'),('Tells you what to fix','—','Score, fillers, pauses, Play at'),
     ('Works without the mic','Yes','Auto and Manual modes'),('Account needed','Varies','None')]
# Illustrative photos (AI-generated mood images), not customers: no names, quotes or ratings on them.
cases=[('Creators','Daily Reels and Shorts without memorising a word.','creators','A creator talking to a phone on a tripod in a warmly lit bedroom, with a ring light behind'),
       ('Teachers and coaches','Lessons that sound like you, not a script.','teachers','A teacher at a desk with a notebook and a mug, explaining to a phone held sideways on a stand'),
       ('Founders and shops','Promos and updates in one take.','founders','A shop owner holding up a candle to a phone on a tripod, shelves of products glowing behind her'),
       ('Actors','Self-tapes with your lines under the lens.','actors','An actor performing to a phone on a tripod against a plain wall, lit by a warm side light')]

home=head('LumiLine: the teleprompter that listens, for iPhone and iPad','Read a script and sound like you didn’t. LumiLine scrolls as you speak, keeps your words under the camera, and shows you which line to fix. First take free.')+f'''<main id="main">
<section class="hero"><div class="wrap">
<span class="chip">{BARS}The teleprompter that listens · iPhone and iPad</span>
<h1 class="serif">Read a script.<br><span class="it">Sound like you didn’t.</span></h1>
<p class="lead">LumiLine scrolls your script as you speak, keeps it right under the camera, and shows you which line to fix. So your take sounds like you, not like reading.</p>
<div class="hero-actions">{store()}<a class="ghost" href="#demo">▶ Watch it work</a><a class="qr-chip" href="{APP_STORE_URL}"><span class="qr"><img src="assets/img/appstore-qr.svg" alt="QR code for LumiLine on the App Store" width="64" height="64"></span><span>Scan with<br>your iPhone</span></a></div>
<p class="hero-meta">First take free · No account · Nothing uploaded</p>
<div class="stage" aria-hidden="true"><div class="fan">
<div class="side l">{phone_shot("Script editor: a script with [cues], read time at the bottom, Record button",.86)}</div>
<div style="position:relative;z-index:1">{live_phone(1.15)}</div>
<div class="side r">{phone_shot("Take review: score ring 78, three fact tiles, quick fixes with Play at",.86)}</div></div>
<span class="chip c1">{BARS}Waits when you pause</span><span class="chip c2">{ic(I["eye"]).replace("<svg","<svg width=15 height=15 style=color:#FFB238")}Words under the lens</span></div>
<button class="motion-toggle" type="button" hidden><span class="ico" aria-hidden="true">❚❚</span><span class="lbl">Pause animation</span></button>
</div></section>

<div class="wrap strip" aria-label="Made for"><span class="label">Made for</span><span>Instagram Reels</span><span>YouTube Shorts</span><span>TikTok</span><span>YouTube</span><span>Online courses</span><span>Self-tapes</span><span>Product promos</span></div>

<section id="features"><div class="wrap">
{H("Everything a take needs.","Nothing it doesn’t.","Three things make a take sound natural: a script that keeps up, eyes on the lens, and knowing what to fix. LumiLine does all three.",center=True)}
<div class="bento">
<article class="tile big span2 row2 reveal"><span class="tag">Voice follow</span><h3>The teleprompter that waits for you.</h3><p>It scrolls word by word as you speak. Pause, breathe or ad-lib, and it waits, then picks up where you rejoin the script. No foot pedal, no speed to fight.</p>
<div class="demo-text" aria-hidden="true" data-reader><span data-status style="display:flex;align-items:center;gap:10px;font-size:13px;color:#C9C5BC">{BARS}<span class="st">Following your voice</span></span><p><span class="read">You’re not lazy. You’re making one of these</span> <span class="now">three</span> mistakes. Number one: <span class="next">you skip the warm-up.</span></p></div></article>
<article class="tile flush row2 reveal"><div style="padding:32px;display:flex;flex-direction:column;gap:10px"><span class="tag">Lens-hug</span><h3>Eye contact, without the stare.</h3><p>Two or three words sit right under the camera, so viewers can’t tell you’re reading.</p></div>
<div class="peek">{phone_shot("Record screen in Lens view: 2–3 words in a narrow card under the camera",.72)}</div></article>
<article class="tile reveal"><span class="ic">{ic(I["auto"])}</span><span class="tag grey">Three ways to scroll</span><h3>Your script, your pace.</h3><p>Voice by default. Auto at your own speed, or set to finish in 30, 60 or 90 s. Manual on a side rail.</p>
<div class="mode-chips" data-cycle><span>{ic(I["mic"])}Voice</span><span>{ic(I["auto"])}Auto</span><span>{ic(I["manual"])}Manual</span></div></article>
<article class="tile span2 row reveal"><div style="display:flex;flex-direction:column;gap:10px"><span class="tag">Fluff check</span><h3>Know which line tripped you up.</h3><p>A score for every take, the words you missed or added, your “um”s and long pauses. Tap Play at, then re-record just that line.</p></div><div style="display:flex;justify-content:center">{review}</div></article>
<article class="tile reveal"><span class="ic">{ic(I["frame"])}</span><span class="tag grey">Vertical or wide</span><h3>One app for every platform.</h3><p>9:16 for Reels and Shorts, 16:9 for YouTube. Turn your phone and the prompter rearranges itself.</p></article>
<article class="tile reveal"><span class="ic">{ic(I["scan"])}</span><span class="tag grey">Scan text</span><h3>Point at a page, get a script.</h3><p>Scan printed notes or a printed script straight into the editor.</p></article>
<article class="tile reveal"><span class="ic">{ic(I["cue"])}</span><span class="tag grey">Cues</span><h3>[0–5 sec Hook] stays quiet.</h3><p>Notes in square brackets show as labels. Nothing waits for you to say them.</p></article>
<article class="tile reveal"><span class="ic">{ic(I["lock"])}</span><span class="tag grey">Private</span><h3>Nothing leaves your device.</h3><p>No account, no tracking. Your face and voice stay on your device.</p></article>
</div></div></section>

<section id="demo"><div class="wrap">
{H("See it work","in 20 seconds.","Muted, captioned, no voice-over needed.")}
<div class="demo"><div class="tablist" role="group" aria-label="Jump to a chapter">{tabs}</div><figure class="panels">{panels}</figure></div>
</div></section>

<section id="how"><div class="wrap">
{H("From script to post","in three steps.")}
<ol class="steps" style="list-style:none;margin:0;padding:0">{"".join(f'<li class="step reveal"><div class="shot">{phone_shot(w,.62)}</div><h3><span class="n">{n}</span>{t}</h3><p>{d}</p></li>' for n,t,d,w in steps)}</ol>
</div></section>

<section id="devices"><div class="wrap">
{H("One app for","iPhone, iPad and iPhone Duo.","Each device gets its own layout. The script always sits by the front camera, so you look at the lens wherever it is.",center=True)}
<div class="devices">
<article class="tile device reveal"><div class="dv"><div class="frame">{phone_shot("Record screen on iPhone: script under the camera, record button",.5)}</div>
<div class="txt"><span class="tag">iPhone</span><h3>Film anywhere.</h3><p>Hold it and film. Use vertical for Reels and Shorts, or turn it sideways for YouTube.</p>
{ticks([("Words right under the camera",False),("9:16 and 16:9",False)])}</div></div></article>
<article class="tile device reveal"><div class="dv"><div class="frame"><div class="tablet" aria-hidden="true"><i class="cam"></i><div class="screen"><img src="assets/img/ipad-record.jpg" alt="" width="1210" height="834" loading="lazy" decoding="async"></div></div></div>
<div class="txt"><span class="tag">iPad</span><h3>A big prompter that knows where the camera is.</h3><p>On iPad the camera can be on the top or the side. LumiLine keeps the script by it in every orientation, and in resized windows.</p>
{ticks([("Takes and review side by side",False),("Space to record, ⌘N new script, ⌘R record",False)])}</div></div></article>
<article class="tile device reveal"><div class="dv"><div class="frame"><div class="foldable"><div class="screen"><img src="assets/img/duo-inner-record.jpg" alt="iPhone Duo opened up: the record controls on one half, the script on the camera's half" width="1144" height="802" loading="lazy" decoding="async"></div></div></div>
<div class="txt"><span class="tag">iPhone Duo</span><h3>Open it up for a bigger prompter.</h3><p>On the big inner display the script sits on the camera’s half and the controls move to the other. Half-open on a desk, it stands up by itself: no tripod, and nothing goes across the fold.</p>
{ticks([("Desk mode when it’s half-open",False),("Scripts beside the editor on the inner display",False),("Works on the outer display too",False)])}</div></div></article>
</div></div></section>

<section><div class="wrap">
{H("Fixed speed was","never your speed.","How LumiLine compares with reading off a fixed-speed teleprompter.")}
<div class="table-wrap reveal"><table class="cmp"><caption class="sr-only">A fixed-speed teleprompter compared with LumiLine</caption>
<thead><tr><th scope="col"><span class="sr-only">Feature</span></th><th scope="col">Fixed-speed prompter</th><th scope="col" class="us">LumiLine</th></tr></thead>
<tbody>{"".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="us">{c}</td></tr>' for a,b,c in cmp)}</tbody></table></div>
</div></section>

<section><div class="wrap">
{H("Made for people","who film themselves.")}
<div class="cases">{"".join(f'<article class="tile flush case reveal"><div class="pic"><img src="assets/img/{f}-600.jpg" srcset="assets/img/{f}-600.jpg 600w, assets/img/{f}.jpg 1122w" sizes="(max-width:600px) 100vw, (max-width:1100px) 50vw, 300px" width="600" height="750" alt="{a}" loading="lazy" decoding="async"></div><div class="txt"><h3>{t}</h3><p>{d}</p></div></article>' for t,d,f,a in cases)}</div>
</div></section>

<section><div class="wrap"><div class="maker reveal">
<div class="tile who"><img class="mark" src="assets/img/maker-icon.jpg" alt="" width="72" height="72" loading="lazy" decoding="async"><div style="display:flex;flex-direction:column;gap:12px"><span class="tag">Made by one developer</span><!-- PLACEHOLDER: write this in your own words --><p class="quote">A few lines in your own words on why you built LumiLine.</p><span class="muted" style="font-size:14px">Your name · Independent iOS developer, India</span></div></div>
<div class="tile know"><span class="tag grey">Good to know</span>{ticks([("iPhone and iPad, iOS 26 or later.",False),("Voice follow is English for now. Auto and Manual work in any language.",False),("Takes stay on your device; there’s no cloud sync yet.",False)])}</div>
</div></div></section>

<section id="pricing"><div class="wrap">
{H("Start free.","Keep every take with Pro.","Prices in US dollars. The App Store shows the price in your currency.",center=True)}
<div class="plans">
<div class="plan reveal"><div><h3>Free</h3><p class="price num">$0</p><p class="muted" style="font-size:14px">Try everything on one take</p></div>{ticks([("1 take, watched in the app",False),("Fluff check on that take",False),("Voice, Auto and Manual scroll",False),("Save to Photos and share",True)])}</div>
<div class="plan best reveal"><span class="badge">BEST VALUE · SAVE 63%</span><div><h3>Pro · Yearly</h3><p class="price num">$34.99 <small>/ year</small></p><p style="font-size:14px;color:#C9C5BC">3 days free, then $2.92 a month</p></div>
{ticks([("Unlimited takes",False),("Save to Photos and share anywhere",False),("Fluff check and tips on every take",False),("Every scroll mode, 9:16 and 16:9, scan text",False)])}{store("Try 3 days free")}<p class="fine">No charge today · Cancel anytime</p></div>
<div class="plan-stack"><div class="plan reveal"><h3>Pro · Monthly</h3><p class="price num">$7.99 <small>/ month</small></p><p class="muted" style="font-size:14px">Everything in Pro, month to month</p></div>
<div class="plan reveal"><h3>Pro · Lifetime</h3><p class="price num">$99.99 <small>once</small></p><p class="muted" style="font-size:14px">Pay once, keep Pro for good</p></div></div>
</div></div></section>

<section id="faq"><div class="wrap faq">
{H("Questions,","answered.")}
<div class="faq-list">{"".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))}</div>
</div></section>

<section id="download"><div class="wrap"><div class="final">
<h2 class="serif">Look at the lens,<br><span class="it">not the words.</span></h2><p class="muted" style="font-size:18px">Your first take is free, with the full fluff check.</p>{store()}<div class="qr-card"><a class="qr" href="{APP_STORE_URL}"><img src="assets/img/appstore-qr.svg" alt="QR code for LumiLine on the App Store" width="112" height="112"></a><span class="qr-text"><b class="wide-only">Or scan with your iPhone camera</b><b class="narrow-only">Sharing with a friend?</b><span class="wide-only">Opens LumiLine on the App Store</span><span class="narrow-only">Their iPhone camera can scan this</span></span></div><p class="fine">No account · No card · iPhone and iPad, iOS 26+</p>
</div></div></section>
</main>
'''+FOOT

# ------------------------------------------------------------------ doc pages
def doc(title,desc,path,h1a,h1b,intro,sections,extra=''):
    secs=''.join(f'<section style="padding:0"><h2>{t}</h2>{c}</section>' for t,c in sections)
    return head(title,desc,path)+f'''<main id="main"><div class="wrap doc">
<aside><span class="tag">{title.split(":")[0].replace("LumiLine ","")}</span><h1 class="serif">{h1a}<br><span class="it">{h1b}</span></h1><p>{intro}</p>{extra}</aside>
<article>{secs}</article></div></main>
'''+FOOT
P_=lambda t:f'<p>{t}</p>'
UL=lambda xs:'<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
contact=f'<div class="contact"><span class="ic">{ic(I["mail"])}</span><strong>Email us</strong><a href="mailto:{EMAIL}">{EMAIL}</a><small>We reply within two working days. Tell us your device or iPad model and iOS version.</small></div>'
support=doc('Support: LumiLine','Help with LumiLine: voice follow, permissions, purchases, storage and contact.','support.html','How can we','help?','Answers to the common questions, and a real person on email for everything else.',[
 ('Voice follow isn’t moving',UL(['Check the microphone and speech recognition are allowed: Settings › LumiLine.','Pick your language in LumiLine Settings › Scrolling › Voice language.','In a loud room, switch to Auto or Manual from the ••• menu on the record screen.','Tap any word in the script to jump there if it gets lost.'])),
 ('The camera or microphone is off',P_('Go to Settings › LumiLine and turn on Camera, Microphone and Speech Recognition. Then reopen LumiLine.')),
 ('Restore my purchase',P_('Open LumiLine › Settings › Restore purchases, signed in with the same Apple Account you bought with. Pro comes back on every iPhone and iPad you use.')),
 ('Cancel or change my subscription',P_('Settings › your name › Subscriptions › LumiLine. Apple handles all payments, so cancelling and refunds go through Apple. For a refund, visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')),
 ('Free up space',P_('Takes are full-quality video, about 75&nbsp;MB a minute. Delete takes you don’t need from a script’s Takes list (swipe left, or tap Select).')),
 ('What you need',UL(['An iPhone or iPad with iOS 26 or iPadOS 26 or later','Voice follow: English (India, US, UK or Australia)']))],contact)
privacy=doc('Privacy policy: LumiLine','How LumiLine handles your data: everything stays on your device. No account, no analytics, no tracking.','privacy.html','Your takes stay','on your device.','Last updated 18 December 2026. Plain English, no surprises.',[
 ('The short version',P_('LumiLine works on your device or iPad. Your scripts, your video takes, your voice and the fluff check never leave your device, and we don’t collect any personal data. There’s no account, no ads, no analytics and no tracking.')),
 ('What stays on your device',UL(['<b>Scripts</b> you write, paste or scan.','<b>Video takes</b> you record, and their fluff-check notes.','<b>Your voice:</b> speech is turned into words on your device with Apple’s on-device speech recognition, only to move the script and check your take.','<b>Settings</b> such as text size and scroll mode.'])),
 ('Permissions we ask for',UL(['<b>Camera</b>: to film you and, if you use Scan text, to read printed text.','<b>Microphone</b>: to record your take and follow your voice.','<b>Speech recognition</b>: to turn your voice into words, on your device.','<b>Add to Photos</b>: only when you save a take to Photos (Pro).'])+P_('You can turn any of these off in Settings › LumiLine.')),
 ('Purchases',P_('Subscriptions and the lifetime purchase are handled by Apple through the App Store. We never see your payment details. Apple tells the app only whether Pro is active.')),
 ('Sharing',P_('A take leaves your device only when you choose to save or share it. Where it goes then is up to you and the app you share to.')),
 ('Backups and deleting your data',P_('Your data is part of your device backup, if you use one. Deleting a take or script removes it from the app. Deleting LumiLine removes everything it stored.')),
 ('Children',P_('LumiLine isn’t aimed at children under 13 and collects no personal data from anyone.')),
 ('Changes',P_('If this policy changes, we’ll update this page and its date. Big changes will also be noted in the app’s update notes.')),
 ('Contact',P_(f'Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.'))])
terms=doc('Terms of use: LumiLine','LumiLine’s terms: Apple’s standard licence, free and Pro, subscriptions, refunds.','terms.html','Simple terms,','fair prices.','Last updated 18 December 2026.',[
 ('Licence',P_('LumiLine is licensed to you under Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard Licensed Application End User License Agreement</a> (EULA), together with the terms below. Where they differ, Apple’s EULA applies.')),
 ('Free and Pro',UL(['Free: one take, watched in the app, with the fluff check.','Pro: unlimited takes, saving and sharing, and the fluff check on every take.'])),
 ('Subscriptions',UL(['Pro Yearly is $34.99 a year with a 3-day free trial for new subscribers. Pro Monthly is $7.99 a month. Prices are in US dollars; the App Store shows your local price.','Payment is charged to your Apple Account when you confirm, or when the free trial ends.','Subscriptions renew automatically unless you turn off auto-renew at least 24 hours before the end of the current period.','Manage or cancel any time in Settings › your name › Subscriptions.','If you cancel during the free trial, you won’t be charged.'])),
 ('Lifetime',P_('Pro Lifetime is a one-time purchase of $99.99 that keeps Pro on your Apple Account for as long as LumiLine is offered on the App Store.')),
 ('Refunds',P_('Apple handles all payments and refunds. Request one at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')),
 ('Your content',P_('Your scripts and takes are yours. We don’t receive them and claim no rights to them. You’re responsible for what you record and share.')),
 ('Contact',P_(f'<a href="mailto:{EMAIL}">{EMAIL}</a>'))])
notfound=head('Page not found: LumiLine','This page doesn’t exist.','404.html')+f'''<main id="main"><section class="hero"><div class="wrap"><h1 class="serif">Lost your place?<br><span class="it">It happens.</span></h1><p class="lead">This page doesn’t exist. Let’s get you back to the script.</p><div class="hero-actions"><a class="btn" href="index.html">Go to the home page</a><a class="ghost" href="support.html">Support</a></div></div></section></main>
'''+FOOT

pages={'index.html':home,'support.html':support,'privacy.html':privacy,'terms.html':terms,'404.html':notfound}
for name,html in pages.items():
    open(os.path.join(OUT,name),'w').write(html)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n')
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>https://{DOMAIN}/{p}</loc></url>\n' for p in ['','support.html','privacy.html','terms.html'])+'</urlset>\n')
print('built', ', '.join(pages))
