#!/usr/bin/env python3
"""Rebuild the static CFG Studio website. Python 3 standard library only."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import re

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://cfgstudio.github.io/'
EMAIL = 'classicfreegames3d@gmail.com'
DEVELOPER = 'https://play.google.com/store/apps/dev?id=8490607248807111211'
catalog = json.loads((ROOT / 'data/games.json').read_text())
editorial = json.loads((ROOT / 'data/editorial.json').read_text())
games = catalog['games']
by_slug = {game['slug']: game for game in games}
order = ['4x4-mountain-climb', 'aislecraft', 'animal-hunting', 'velocity-chaos-x', 'track-master', 'taxi-driving', 'mountain-climb-4x4', 'offroad-mountain-drive']
ordered = [by_slug[slug] for slug in order]
N = len(ordered)

def e(value):
    return escape(str(value), quote=True)

def icon(name, extra=''):
    paths = {
        'play': '<path d="m9 5 11 7-11 7V5Z" fill="currentColor" stroke="none"/>',
        'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
        'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4.5 4.5"/>',
        'mountain': '<path d="m2 20 7-14 5 8 3-5 5 11H2Z"/><path d="m6.5 11 2.5 2 2.5-2"/>',
        'car': '<path d="m4 10 2-6h12l2 6M3 11h18v8H3zM6 19v2m12-2v2M6 14h2m8 0h2M3 11l-1-2m19 2 1-2"/>',
        'box': '<path d="m3 7 9-4 9 4v11l-9 4-9-4V7Zm0 0 9 4 9-4M12 11v11M7 5l10 4v5"/>',
        'target': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 1v4m0 14v4M1 12h4m14 0h4"/>',
        'flag': '<path d="M5 22V3m0 1c5-4 9 4 15 0v11c-6 4-10-4-15 0"/>',
        'compass': '<circle cx="12" cy="12" r="9"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z"/>',
        'spark': '<path d="m12 2 2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2Z"/>',
        'scan': '<path d="M7 3H3v4m14-4h4v4M3 17v4h4m14-4v4h-4M7 7v10m4-10v10m3-10v10m3-10v10"/>',
        'android': '<path d="m7 5-2-3m12 3 2-3M4 10a8 8 0 0 1 16 0v8H4V10ZM8 18v4m8-4v4M1 11v6m22-6v6"/><path d="M8 8h.01M16 8h.01" stroke-width="3"/>',
    }
    return f'<svg class="icon {e(extra)}" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths.get(name, paths["spark"])}</svg>'

def store_url(game):
    return game['sourceUrl'] if game['slug'] == 'mountain-climb-4x4' else game['storeUrl']

def store_button(game=None, label='Get it on Google Play', extra=''):
    return f'<a class="button button-primary {extra}" href="{e(store_url(game) if game else DEVELOPER)}" target="_blank" rel="noopener noreferrer">{icon("play")}{e(label)}</a>'

def image(asset, prefix, alt='', css='', lazy=True, priority=False, variant=None):
    use = asset.get('variants', {}).get(variant, asset) if variant else asset
    attrs = f' src="{e(prefix + use["local"])}" width="{use["width"]}" height="{use["height"]}" alt="{e(alt)}"'
    if css:
        attrs += f' class="{e(css)}"'
    attrs += ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    if priority:
        attrs += ' fetchpriority="high"'
    if not variant and 'card' in asset.get('variants', {}):
        small = asset['variants']['card']
        attrs += f' srcset="{e(prefix + small["local"])} {small["width"]}w, {e(prefix + asset["local"])} {asset["width"]}w" sizes="(max-width:650px) 100vw, (max-width:900px) 50vw, 40vw"'
    return '<img' + attrs + '>'

def header(prefix, active=''):
    nav = [('games/', 'Games'), ('about.html', 'Our studio'), ('support.html', 'Player support')]
    desktop = ''.join(f'<a class="nav-link" href="{prefix}{url}"'+(' aria-current="page"' if active == title else '')+f'>{title}</a>' for url, title in nav)
    mobile = ''.join(f'<a href="{prefix}{url}"'+(' aria-current="page"' if active == title else '')+f'>{title}</a>' for url, title in nav)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header"><div class="container header-inner">
      <a class="brand" href="{prefix}index.html" aria-label="CFG Studio home"><img src="{prefix}assets/brand/cfg-mark.svg" width="42" height="42" alt=""><span class="brand-wordmark">CFG <span>STUDIO</span></span></a>
      <nav class="desktop-nav" aria-label="Main navigation">{desktop}</nav>
      {store_button(label='Find us on Google Play', extra='button-small header-store-button')}
      <button class="menu-button" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-navigation" aria-label="Open navigation">{icon('menu')}</button>
    </div><nav id="mobile-navigation" class="mobile-nav" data-mobile-nav aria-label="Mobile navigation" hidden>{mobile}{store_button(label='Find us on Google Play')}</nav></header>'''

def footer(prefix):
    return f'''<footer class="site-footer"><div class="container">
      <div class="footer-main"><div class="footer-brand">
        <a class="brand" href="{prefix}index.html"><img src="{prefix}assets/brand/cfg-mark.svg" width="42" height="42" alt=""><span class="brand-wordmark">CFG <span>STUDIO</span></span></a>
        <p>Small screen. Big adventure.<br>Find your next world with CFG Studio.</p>
      </div><div class="footer-links">
        <div class="footer-col"><strong>Explore</strong><a href="{prefix}games/">All games</a><a href="{prefix}about.html">Our studio</a><a href="{e(DEVELOPER)}" target="_blank" rel="noopener noreferrer">Google Play</a></div>
        <div class="footer-col"><strong>For players</strong><a href="{prefix}support.html">Player support</a><a href="{prefix}privacypolicy.html">Privacy policy</a><a href="mailto:{EMAIL}">Get in touch</a></div>
      </div></div><div class="footer-bottom"><span>© 2026 CFG Studio. All rights reserved.</span><span>Made for the joy of play.</span><a href="{prefix}privacypolicy.html">Privacy &amp; player care</a></div>
    </div></footer>'''

def page(path, title, description, body, active='', og=None, schema=None, noindex=False):
    depth = len(Path(path).parts) - 1
    prefix = '../' * depth
    canonical_path = path[:-10] if path.endswith('index.html') else path
    canonical = BASE + canonical_path
    og = og or by_slug['animal-hunting']['feature']['local']
    schema_tag = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False).replace('</', '<\\/') + '</script>' if schema else ''
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description)}"><meta name="theme-color" content="#0c1111">
<link rel="canonical" href="{e(canonical)}"><link rel="icon" type="image/svg+xml" href="{prefix}assets/brand/cfg-mark.svg">
<meta property="og:type" content="website"><meta property="og:site_name" content="CFG Studio"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{e(canonical)}"><meta property="og:image" content="{BASE + e(og)}"><meta property="og:image:width" content="1024"><meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="stylesheet" href="{prefix}assets/css/styles.css"><script src="{prefix}assets/js/site.js" defer></script>{schema_tag}</head>
<body>{header(prefix, active)}<main id="main">{body}</main>{footer(prefix)}</body></html>'''
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(document, encoding='utf-8')

def card(game, prefix, reveal=False):
    info = editorial[game['slug']]
    searchable = ' '.join([game['title'], game['category'], info['genre'], info['tagline'], info['intro']])
    return f'''<article class="game-card" data-game-card data-genre="{e(info['genre'])}" data-search="{e(searchable)}"{' data-reveal' if reveal else ''}>
      <a class="game-card-link" href="{prefix}games/{game['slug']}/">
        <div class="card-media">{image(game['feature'], prefix, game['title'] + ' official artwork')}<span class="card-explore">Explore game</span></div>
        <div class="card-content">{image(game['icon'], prefix, '', 'card-icon', variant='icon')}<div class="card-copy"><span class="card-tag">{e(info['genre'])}</span><h3>{e(game['title'])}</h3><p>{e(info['tagline'])}</p></div><span class="card-icon-end">{icon('play')}</span></div>
      </a></article>'''

def bottom_cta(prefix, title='Let’s talk games.', text='Need a hand, have a question, or just want to say hello?'):
    return f'<section class="bottom-cta"><div class="container cta-inner"><div><h2>{title}</h2><p>{text}</p></div><a class="button button-secondary" href="{prefix}support.html">Get in touch</a></div></section>'

def make_home():
    hero = by_slug['animal-hunting']
    studio_one, studio_two = by_slug['velocity-chaos-x'], by_slug['aislecraft']
    body = f'''<section class="home-hero" aria-labelledby="home-heading">
      <div class="hero-art">{image(hero['feature'], '', '', lazy=False, priority=True)}</div>
      <div class="container hero-inner"><div class="hero-copy">
        <span class="eyebrow">CFG Studio · Made for the joy of play</span><h1 id="home-heading">Big worlds.<br>Pocket <em>sized.</em></h1>
        <p class="hero-description">From mountain roads to wild frontiers. Discover games that turn a little free time into your next great escape.</p>
        <div class="button-row"><a class="button button-primary" href="games/">Explore our games</a><a class="button button-secondary" href="about.html">Meet the studio</a></div>
        <div class="hero-meta"><span>{N} games to discover</span><span>Built for Android</span></div>
      </div><a class="hero-feature" href="games/{hero['slug']}/">{image(hero['icon'], '', '', lazy=False, variant='icon')}<div><p class="feature-label">In the wild</p><h2>{e(hero['title'])}</h2></div><span class="play-dot">{icon('play')}</span></a></div>
    </section>
    <div class="hero-bottom-line"><div class="container hero-bottom-inner"><p class="hero-bottom-text">A little challenge. <strong>A lot to explore.</strong></p><div class="genre-words"><span>{icon('flag')}Racing</span><span>{icon('mountain')}Offroad</span><span>{icon('box')}Simulation</span><span>{icon('target')}Action</span></div></div></div>
    <section class="section home-games"><div class="container"><div class="section-top"><div><span class="eyebrow">The collection</span><h2 class="section-title">Find your next<br>favorite.</h2></div><a class="text-link" href="games/">Browse all {N} games</a></div><div class="game-grid home-grid">{''.join(card(g, '', True) for g in ordered)}</div></div></section>
    <section class="section studio-teaser"><div class="container studio-grid"><div><span class="eyebrow">A studio with a playful side</span><h2 class="section-title">Different worlds.<br>Same love<br>of play.</h2><p class="section-lead">A perfectly timed turn. A tough mission finally finished. A tiny shop becoming something bigger. We create mobile games around those little moments that make you want one more go.</p><a class="text-link" href="about.html">A little about CFG Studio</a></div><div class="studio-collage" aria-label="Racing and simulation from our collection">{image(studio_one['screenshots'][1], '', 'Racing in Velocity Chaos X')}{image(studio_two['screenshots'][0], '', 'Working the checkout in AisleCraft')}<span class="collage-label">YOUR NEXT<br>ADVENTURE<br>STARTS HERE</span></div></div></section>
    {bottom_cta('')}'''
    schema = {'@context':'https://schema.org','@type':'Organization','name':'CFG Studio','url':BASE,'email':EMAIL,'logo':BASE+'assets/brand/cfg-mark.svg','sameAs':[DEVELOPER]}
    page('index.html', 'CFG Studio — Small screen. Big adventure.', 'Discover the CFG Studio collection of Android games. Explore offroad adventures, car racing, action and simulation, with screenshots and Google Play links.', body, schema=schema)

def make_catalogue():
    prefix = '../'
    filters = ''.join(f'<button class="filter-button" type="button" data-filter="{genre}" aria-pressed="{str(genre == "All").lower()}">{"All games" if genre == "All" else genre}</button>' for genre in ['All','Driving','Racing','Simulation','Action'])
    body = f'''<section class="page-hero container"><span class="eyebrow">The CFG Studio collection</span><h1>One more game.<br><span class="accent">A whole new world.</span></h1><p>Choose your kind of escape. Explore every game in our collection, from open roads to your very own store.</p></section>
    <section class="catalogue-section container" aria-label="Game catalog"><div class="catalog-tools"><div class="filters" role="group" aria-label="Filter by genre">{filters}</div><label class="search-field">{icon('search')}<span class="sr-only">Search games</span><input data-game-search type="search" placeholder="Search the collection" autocomplete="off"></label></div>
    <p class="catalog-status" data-result-count role="status" aria-live="polite">All {N} games · Find your next favorite</p><div class="game-grid" data-catalogue>{''.join(card(g, prefix) for g in ordered)}</div>
    <div class="empty-state" data-empty-state hidden><h2>A different adventure, perhaps?</h2><p>No games match this search. Try another title or explore the full collection.</p><button class="button button-primary" type="button" data-reset-filters>Show all games</button></div>
    <p class="regional-note">Our full collection includes titles offered in different regions. Google Play will show availability for your country and device.</p></section>{bottom_cta(prefix, 'A question before you play?', 'Find useful answers or get in touch with the studio.')}'''
    schema = {'@context':'https://schema.org','@type':'ItemList','name':'CFG Studio games','numberOfItems':N,'itemListElement':[{'@type':'ListItem','position':i+1,'name':g['title'],'url':BASE+'games/'+g['slug']+'/'} for i,g in enumerate(ordered)]}
    page('games/index.html', 'Our games — CFG Studio', 'Explore all eight CFG Studio games. Search by title or browse driving, racing, action and simulation games for Android.', body, 'Games', schema=schema)

def lightbox():
    return '''<dialog class="lightbox" data-lightbox aria-labelledby="screenshot-title"><div class="lightbox-top"><p class="lightbox-caption" id="screenshot-title" data-lightbox-caption>Game screenshot</p><button class="lightbox-close" data-lightbox-close type="button" aria-label="Close screenshot viewer">×</button></div><img class="lightbox-image" data-lightbox-image alt=""><div class="lightbox-bottom"><span class="lightbox-counter" data-lightbox-counter aria-live="polite"></span><div class="gallery-controls"><button class="gallery-button" type="button" data-lightbox-previous>Previous</button><button class="gallery-button" type="button" data-lightbox-next>Next</button></div></div></dialog>'''

def make_game(game):
    prefix = '../../'
    info = editorial[game['slug']]
    shots = ''
    for i, shot in enumerate(game['screenshots']):
        portrait = ' portrait' if shot['height'] > shot['width'] else ''
        shots += f'''<a class="screenshot-button{portrait}" href="{prefix + shot['local']}" target="_blank" rel="noopener" data-screenshot data-full="{prefix + shot['local']}" data-caption="{e(game['title'])}" aria-label="View screenshot {i+1} of {len(game['screenshots'])} for {e(game['title'])}">{image(shot, prefix, game['title'] + ' — store screenshot ' + str(i+1))}<span class="zoom-label">View full screen</span></a>'''
    feats = ''.join(f'<div class="feature-item">{icon(name)}<h3>{e(title)}</h3><p>{e(copy)}</p></div>' for name,title,copy in info['features'])
    full_description = ''.join('<p>'+e(paragraph).replace('\n','<br>')+'</p>' for paragraph in game['descriptionText'].split('\n\n') if paragraph.strip())
    similar = [g for g in ordered if g['slug'] != game['slug']]
    similar.sort(key=lambda g: editorial[g['slug']]['genre'] != info['genre'])
    facts = [('Downloads',game['downloads']),('Genre',game['category']),('Audience',game['contentRating']),('Platform','Android')]
    facts_html = ''.join(f'<div><dt>{e(label)}</dt><dd>{e(value)}</dd></div>' for label,value in facts)
    rating = f' · {game["rating"]} Google Play rating' if game.get('rating') else ''
    purchase = ' · In-app purchases' if game.get('hasInAppPurchases') else ''
    body = f'''<section class="game-hero">{image(game['feature'], prefix, '', 'game-hero-bg', lazy=False, priority=True)}<div class="container"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="{prefix}index.html">Home</a><span aria-hidden="true">/</span><a href="{prefix}games/">Games</a><span aria-hidden="true">/</span><span class="current-crumb" aria-current="page">{e(game['title'])}</span></nav><div class="game-hero-inner">{image(game['icon'], prefix, '', 'game-heading-icon', lazy=False, variant='icon')}<span class="eyebrow">{e(info['genre'])} · CFG Studio</span><h1>{e(game['title'])}</h1><p class="game-intro">{e(info['intro'])}</p><div class="button-row">{store_button(game)}<a class="button button-secondary" href="#screenshots">View screenshots</a></div></div></div></section>
    <div class="container"><dl class="game-facts">{facts_html}</dl><p class="snapshot-note">Google Play information checked 30 November 2026. Availability varies by region.</p></div>
    <section class="screenshots-section container" id="screenshots" aria-labelledby="screenshots-heading"><div class="section-top"><div><span class="eyebrow">A closer look</span><h2 class="section-title" id="screenshots-heading">See it in action.</h2></div><div class="gallery-controls"><button class="gallery-button" type="button" data-gallery-previous aria-label="Previous screenshots">Previous</button><button class="gallery-button" type="button" data-gallery-next aria-label="Next screenshots">Next</button></div></div><div class="screenshot-gallery" data-gallery>{shots}</div></section>
    <section class="game-overview"><div class="container overview-grid"><div class="overview-title"><span class="eyebrow">Inside the game</span><h2>{e(info['tagline'])}</h2></div><div class="overview-copy"><p>{e(info['overview'])}</p><div class="feature-list">{feats}</div><p class="game-updated"><strong>Updated {e(game['updated'])}</strong> · Contains ads{purchase}{rating}</p><details class="description-accordion"><summary>Read the full Google Play description</summary><div class="store-description">{full_description}<p><a class="text-link" href="{e(game['sourceUrl'])}" target="_blank" rel="noopener noreferrer">View the Google Play listing</a></p></div></details></div></div></section>
    <section class="game-recommendations container"><div class="section-top"><div><span class="eyebrow">Keep exploring</span><h2 class="section-title">Your next adventure.</h2></div><a class="text-link" href="{prefix}games/">Explore all games</a></div><div class="game-grid">{''.join(card(g, prefix) for g in similar[:3])}</div></section>
    <section class="container game-download"><div class="download-copy">{image(game['icon'], prefix, '', variant='icon')}<div><h2>Ready to play {e(game['title'])}?</h2><p>Your next adventure is waiting on Google Play.</p></div></div>{store_button(game, 'View on Google Play')}</section>{lightbox()}'''
    schema = {'@context':'https://schema.org','@type':'VideoGame','name':game['title'],'description':info['intro'],'url':BASE+'games/'+game['slug']+'/','image':BASE+game['feature']['local'],'screenshot':[BASE+s['local'] for s in game['screenshots']],'operatingSystem':'Android','genre':game['category'],'publisher':{'@type':'Organization','name':'CFG Studio','url':BASE},'sameAs':game['storeUrl']}
    page(f'games/{game["slug"]}/index.html', game['title']+' — CFG Studio', info['intro'], body, 'Games', og=game['feature']['local'], schema=schema)

def make_about():
    visual = by_slug['animal-hunting']
    body = f'''<div class="container about-hero"><section class="page-hero"><span class="eyebrow">Hello. We’re CFG Studio.</span><h1>We make room<br>for <span class="accent">a little play.</span></h1><p>A mobile game studio with a soft spot for open roads, bold challenges and everyday worlds you can make your own.</p></section><div class="about-visual">{image(visual['feature'], '', 'Wilderness artwork from Animal Hunting: Shooting Games', lazy=False)}<div class="about-visual-caption"><span class="eyebrow">New places. New possibilities.</span><h2>Adventure looks good<br>on a small screen.</h2><p>Explore the worlds of CFG Studio.</p></div></div></div>
    <section class="container section about-story"><div><span class="eyebrow">Our kind of games</span><h2>Different journeys.<br>One playful spirit.</h2><span class="about-game-count">{N} games · Android · CFG Studio</span></div><div class="story-copy"><p>We create mobile games for the moments when you want to go somewhere else. A winding mountain road. The quiet of the wilderness. The rush of the next race. Or a neighborhood shop that’s entirely yours.</p><p>Our collection brings together driving, racing, action and simulation. Some games ask for precision. Some invite you to build and grow. All of them start with the same idea: find something you enjoy, and give it another go.</p><p>You’ll find the full CFG Studio collection here, with a closer look at every game and a direct link to its official Google Play page.</p></div></section>
    <section class="section studio-values"><div class="container values-grid"><div class="value-item">{icon('mountain')}<h3>Worlds to explore.</h3><p>From exposed mountain roads to forest hunting grounds, the setting is part of the adventure.</p></div><div class="value-item">{icon('target')}<h3>Something to master.</h3><p>A cleaner racing line, a carefully timed shot or a better stocked store. There’s always another goal in sight.</p></div><div class="value-item">{icon('play')}<h3>Your kind of play.</h3><p>Find an action challenge, settle into a simulation or head out for another drive. The choice is yours.</p></div></div></section>
    <section class="section container"><div class="section-top"><div><span class="eyebrow">Meet the collection</span><h2 class="section-title">Find your world.</h2></div><a class="text-link" href="games/">See all {N} games</a></div><div class="game-grid">{''.join(card(by_slug[s], '') for s in ['4x4-mountain-climb','animal-hunting','aislecraft'])}</div></section>{bottom_cta('', 'Say hello to the studio.', 'Player questions, feedback and conversations start here.')}'''
    page('about.html', 'Our studio — CFG Studio', 'Meet CFG Studio, the mobile game studio behind offroad adventures, car racing, hunting missions and everyday simulations for Android.', body, 'Our studio')

def make_support():
    options = ''.join(f'<option value="{e(g["title"])}">{e(g["title"])}</option>' for g in ordered)
    links = ''.join(f'<a class="support-game-link" href="mailto:{EMAIL}?subject={quote("Support: "+g["title"])}">{image(g["icon"], "", "", variant="icon")}<div><h3>{e(g["title"])}</h3><span>Email game support</span></div></a>' for g in ordered)
    body = f'''<section class="page-hero container"><span class="eyebrow">Player support</span><h1>Let’s get you<br><span class="accent">back to playing.</span></h1><p>A question, a tricky issue or an idea to share? We’d like to hear from you.</p></section>
    <section class="container support-layout"><div class="support-card"><span class="eyebrow">A direct line to CFG Studio</span><h2>How can we help?</h2><p>Choose a game and send us an email. Tell us what happened, and include your device model, Android version and game version if you can.</p><a class="support-email" href="mailto:{EMAIL}">{EMAIL}</a><label class="support-label" for="support-game">Which game is it about?</label><select class="support-select" id="support-game" data-support-game><option value="">General enquiry</option>{options}</select><div class="button-row"> <a class="button button-primary" href="mailto:{EMAIL}?subject=CFG%20Studio%20support" data-support-email>Write an email</a><button class="button button-quiet" type="button" data-copy-email>Copy email</button></div><span class="copy-status" data-copy-status role="status" aria-live="polite"></span><div class="support-mini">Your email app opens when you choose “Write an email”. You can review your message before sending it.</div></div>
    <div><span class="eyebrow">A few helpful answers</span><div class="faq-group"><details><summary>Where can I download the games?</summary><p>Every game page on this site links to its official Google Play listing. You can also browse the <a href="{e(DEVELOPER)}" target="_blank" rel="noopener noreferrer">CFG Studio developer page</a>. Availability depends on your country and device.</p></details><details><summary>Can I play without an internet connection?</summary><p>Several games in our collection offer offline gameplay. Ads, optional video rewards and other connected features may still require internet. Check the individual game page or Google Play description for details.</p></details><details><summary>A game isn’t working as expected. What should I send?</summary><p>Email us the game name, a short description of what happened, your device model and your Android and game versions. A screenshot or a description of the steps that led to the issue helps us understand it.</p></details><details><summary>How do I find game updates?</summary><p>Open the game’s official Google Play listing to check whether an update is available for your device. Your installed apps and their updates can also be found in Google Play.</p></details><details><summary>How can I ask about privacy or my data?</summary><p>Read our <a href="privacypolicy.html">privacy policy</a> for information about our games and the services they use. You can send privacy questions and data-related requests to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></details><details><summary>Can I send feedback or suggest an idea?</summary><p>Absolutely. Email us the game name and your suggestion. Whether it’s a route you’d love to drive or a small improvement that would make your day, we welcome feedback.</p></details></div></div></section>
    <section class="support-games container"><span class="eyebrow">Game-specific help</span><h2 class="section-title">Pick your game.</h2><div class="support-game-grid">{links}</div></section>'''
    page('support.html', 'Player support — CFG Studio', 'Get help with CFG Studio games. Find game-specific support, read frequently asked questions and contact classicfreegames3d@gmail.com.', body, 'Player support')

def make_privacy():
    content = (ROOT / 'data/privacy-content.html').read_text()
    sections = []
    def add_id(match):
        heading = match.group(1)
        number = len(sections) + 1
        anchor = f'policy-{number}'
        sections.append((anchor, re.sub(r'^\d+\.\s*','',heading)))
        return f'<h2 id="{anchor}">{heading}</h2>'
    content = re.sub(r'<h2>(.*?)</h2>', add_id, content, flags=re.S)
    toc = ''.join(f'<a href="#{anchor}">{e(title)}</a>' for anchor,title in sections)
    body = f'''<section class="page-hero container"><span class="eyebrow">Privacy &amp; player care</span><h1>Your privacy.<br><span class="accent">Clearly explained.</span></h1><p>How CFG Studio handles information when you use our games, and how to get in touch with a question.</p></section><div class="container policy-layout"><nav class="policy-toc" aria-label="Privacy policy sections"><strong>In this policy</strong>{toc}</nav><article class="policy-content" aria-label="CFG Studio privacy policy">{content}</article></div>'''
    page('privacypolicy.html', 'Privacy policy — CFG Studio', 'Read the CFG Studio privacy policy, including information collection, analytics, advertising, privacy rights and contact details.', body)

def make_404():
    body = '<section class="container not-found"><span class="eyebrow">A small detour</span><h1>404</h1><h2>This route doesn’t lead to a game.</h2><p>The page may have moved. There are plenty of other adventures waiting.</p><div class="button-row"><a class="button button-primary" href="/games/">Explore our games</a><a class="button button-secondary" href="/">Go to the homepage</a></div></section>'
    page('404.html', 'Page not found — CFG Studio', 'Find your next adventure in the CFG Studio game collection.', body, noindex=True)
    # GitHub Pages serves this file at arbitrary depths; its shared links must be rooted.
    file = ROOT / '404.html'
    text = file.read_text()
    text = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]+)"', r'\1="/\2"', text)
    file.write_text(text)

def make_metadata():
    paths = ['', 'games/', 'about.html', 'support.html', 'privacypolicy.html'] + ['games/'+g['slug']+'/' for g in ordered]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE+p}</loc><lastmod>2026-11-30</lastmod></url>\n' for p in paths) + '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(xml)
    (ROOT / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+BASE+'sitemap.xml\n')
    (ROOT / '.nojekyll').write_text('')

if __name__ == '__main__':
    make_home()
    make_catalogue()
    for game in ordered:
        make_game(game)
    make_about()
    make_support()
    make_privacy()
    make_404()
    make_metadata()
    print(f'Built {N} game pages and 6 site pages. No network or build dependencies required.')
