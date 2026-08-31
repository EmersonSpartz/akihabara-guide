# -*- coding: utf-8 -*-
import json, csv, html, urllib.parse

d = json.load(open('data.json'))

CATS = [
 ("Themed venue",       "#ff4d6d", "The big set-pieces. Full-build worlds you eat and drink inside."),
 ("Concept cafe",       "#c77dff", "Concafes with a real, legible theme: hospitals, prisons, convents, bathhouses, detective agencies. This is the bulk of the signs you can't read."),
 ("Maid cafe",          "#ff8fab", "The classic format. Included because the good ones are genuinely different from each other, and a few open in the daytime."),
 ("Male staff & butler", "#7b8cff", "Butler cafes, garcon cafes, otokonoko (crossdressing) cafes. The half of the scene English guides skip entirely."),
 ("Idol venue",         "#f72585", "Where the staff serving you get on stage later."),
 ("Anisong & game bar", "#2ec4b6", "Anime-song DJ bars, karaoke bars, barcades and board-game bars. Drinking, not table service."),
 ("Shisha",             "#4cc9f0", "Shisha lounges, including four that are also concept cafes."),
 ("Animal cafe",        "#f77f00", "Real animals: owls, cats, hedgehogs, reptiles."),
 ("Historic Kanda",     "#ffb703", "10 min south. Pre-war wooden Tokyo that survived the bombing. Completely different register, arguably the best food here."),
 ("Curry & local food", "#e76f51", "Akihabara is a serious curry town. This is the one to beat."),
 ("Bar / craft",        "#9bc53d", "Craft beer, distilling and the converted railway arches."),
]
ORDER = {c[0]: i for i, c in enumerate(CATS)}
d.sort(key=lambda v: (ORDER[v['cat']], -v['pick'], v['en']))

def is_late(v):
    # "open late" = last call at or after midnight
    h = v['hours'].lower()
    return int(any(t in h for t in ("24:00","25:00","26:00","27:00","01:00","02:00","03:00",
                                    "04:00","04:30","05:00","late night","–late","-late")))
for v in d:
    v['late'] = is_late(v)

def jpline(v):
    if any('\u3040' <= ch <= '\u30ff' or '\u4e00' <= ch <= '\u9fff' for ch in v['n']):
        return '<div class="jp">' + html.escape(v['n']) + '</div>'
    return ''

def gmaps(v):
    """Name search ANCHORED at the verified coordinates, so a generic shop name
    (EMPEROR, Pinkie, &me...) cannot drift to a same-named place elsewhere."""
    return (f"https://www.google.com/maps/search/{urllib.parse.quote(v['n'])}"
            f"/@{v['lat']},{v['lng']},19z")

def pin(v):
    """Pure coordinates. Cannot resolve to the wrong place, ever."""
    return f"https://www.google.com/maps/search/?api=1&query={v['lat']},{v['lng']}"

def walk(v):
    """Walking directions straight to the coordinates."""
    return (f"https://www.google.com/maps/dir/?api=1&destination={v['lat']},{v['lng']}"
            f"&travelmode=walking")

def slug(v):
    import hashlib
    return hashlib.md5(v['n'].encode('utf-8')).hexdigest()[:8]

# ---------- CSV for Google My Maps import ----------
with open('akihabara-google-my-maps-import.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['Name','Latitude','Longitude','Category','Theme','Hours','Food','Alcohol','Shisha','Address','Map pin','Search by name'])
    for v in d:
        w.writerow([f"{v['en']} / {v['n']}", v['lat'], v['lng'], v['cat'], v['theme'], v['hours'],
                    'Yes' if v['food'] else 'No', 'Yes' if v['booze'] else 'No',
                    'Yes' if v['shisha'] else 'No', v['addr'], pin(v), gmaps(v)])

# ---------- KML ----------
def esc(s): return html.escape(str(s))
k = ['<?xml version="1.0" encoding="UTF-8"?>','<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',
     '<name>Akihabara — themed cafes, bars &amp; experiences</name>']
ICON = {"Themed venue":"ff6d4dff","Concept cafe":"ffff7dc7","Maid cafe":"ffab8fff",
        "Male staff & butler":"ffff8c7b","Idol venue":"ff8525f7","Anisong & game bar":"ffb6c42e",
        "Shisha":"fff0c94c","Animal cafe":"ff007ff7","Historic Kanda":"ff03b7ff",
        "Curry & local food":"ff516fe7","Bar / craft":"ff3dc59b"}
for c,_,_ in CATS:
    k.append(f'<Style id="s{ORDER[c]}"><IconStyle><color>{ICON[c]}</color><scale>1.1</scale>'
             '<Icon><href>http://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle></Style>')
for c,_,_ in CATS:
    k.append(f'<Folder><name>{esc(c)}</name>')
    for v in [x for x in d if x['cat']==c]:
        tags = " · ".join([t for t,b in [("Food",v['food']),("Alcohol",v['booze']),("Shisha",v['shisha'])] if b]) or "Drinks only"
        desc = f"{v['theme']}\n\nHOURS: {v['hours']}\nHAS: {tags}\n{v['addr']}"
        k.append(f'<Placemark><name>{esc(v["en"])}</name><styleUrl>#s{ORDER[c]}</styleUrl>'
                 f'<description>{esc(desc)}</description>'
                 f'<Point><coordinates>{v["lng"]},{v["lat"]},0</coordinates></Point></Placemark>')
    k.append('</Folder>')
k.append('</Document></kml>')
open('akihabara-map.kml','w',encoding='utf-8').write("\n".join(k))

# ---------- HTML ----------
cards, pins = [], []
for i, v in enumerate(d):
    col = dict((c[0], c[1]) for c in CATS)[v['cat']]
    badges = "".join(
        f'<span class="b b-{cls}">{lbl}</span>'
        for lbl, cls, on in [("Food","f",v['food']),("Alcohol","a",v['booze']),("Shisha","s",v['shisha'])] if on)
    if not (v['food'] or v['booze'] or v['shisha']):
        badges = '<span class="b b-n">No food or drink service</span>'
    pick = '<span class="pick">Top pick</span>' if v['pick'] else ''
    cards.append(f'''<article class="card" id="c{i}" data-i="{i}" data-id="{slug(v)}" data-food="{v['food']}" data-booze="{v['booze']}" data-shisha="{v['shisha']}" data-late="{v['late']}" data-pick="{v['pick']}" style="--c:{col}">
<header><div class="ct">{html.escape(v['cat'])}</div>{pick}<button class="x" title="Remove this one">&times;</button></header>
<h3>{html.escape(v['en'])}</h3>
{jpline(v)}
<p class="th">{html.escape(v['theme'])}</p>
<div class="hrs"><span>Hours</span>{html.escape(v['hours'])}</div>
<div class="badges">{badges}</div>
<div class="links"><a href="{walk(v)}" target="_blank" rel="noopener">Walk here</a><a href="{gmaps(v)}" target="_blank" rel="noopener">Look up shop</a><a href="{html.escape(v['url'])}" target="_blank" rel="noopener">Source</a></div>
<div class="addr">{html.escape(v['addr'])}</div></article>''')
    pins.append({"i":i,"lat":v['lat'],"lng":v['lng'],"n":v['en'],"jp":v['n'],"c":col,"cat":v['cat'],
                 "h":v['hours'],"g":walk(v),"gl":gmaps(v),"f":v['food'],"a":v['booze'],"s":v['shisha'],
                 "l":v['late'],"p":v['pick']})

legend = "".join(f'<span class="lg"><i style="background:{c[1]}"></i>{c[0]}</span>' for c in CATS)
secnav = "".join(f'<a href="#s{ORDER[c[0]]}" style="--c:{c[1]}">{c[0]} <b data-navcount="{ORDER[c[0]]}">{len([x for x in d if x["cat"]==c[0]])}</b></a>' for c in CATS)

body_secs = []
for c, col, blurb in CATS:
    items = [x for x in d if x['cat'] == c]
    idxs = [d.index(x) for x in items]
    body_secs.append(f'<section id="s{ORDER[c]}" data-sec="{ORDER[c]}"><h2 style="--c:{col}">{c} <span data-count>{len(items)}</span></h2>'
                     f'<p class="blurb">{html.escape(blurb)}</p><div class="grid">'
                     + "".join(cards[j] for j in idxs) + '</div></section>')

HTML = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Akihabara Experience Map</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
</head><body>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#0b0b12;color:#e9e6f0;font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,sans-serif}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 22px 90px}}
h1{{font-size:clamp(30px,5vw,50px);letter-spacing:-.02em;margin:38px 0 10px;line-height:1.05}}
h1 em{{font-style:normal;color:#ff4d6d}}
.sub{{color:#a29db5;max-width:66ch;margin:0 0 26px;font-size:16px}}
.sub b{{color:#e9e6f0;font-weight:600}}
#map{{height:560px;border-radius:14px;border:1px solid #262336;margin-bottom:12px}}
.leaflet-container{{background:#12111c}}
.leaflet-tile-pane{{filter:invert(1) hue-rotate(180deg) brightness(.95) contrast(.88) saturate(.5)}}
.leaflet-control-attribution{{background:rgba(11,11,18,.8)!important;color:#57526b!important}}
.leaflet-control-attribution a{{color:#7d7793!important}}
.leaflet-bar a{{background:#1d1934!important;color:#e9e6f0!important;border-color:#2b2740!important}}
.legend{{display:flex;flex-wrap:wrap;gap:8px 18px;margin:0 0 34px;font-size:13px;color:#a29db5}}
.lg i{{width:10px;height:10px;border-radius:50%;display:inline-block;margin-right:7px;vertical-align:middle}}
.nav{{display:flex;flex-wrap:wrap;gap:9px;margin:0 0 44px}}
.nav a{{color:#e9e6f0;text-decoration:none;border:1px solid #2b2740;border-left:3px solid var(--c);
 padding:8px 14px;border-radius:8px;font-size:13.5px;background:#141221}}
.nav a b{{color:#7d7793;font-weight:600;margin-left:4px}}
.nav a:hover{{background:#1c1930}}
section{{margin:0 0 56px;scroll-margin-top:16px}}
h2{{font-size:22px;margin:0 0 4px;padding-left:13px;border-left:4px solid var(--c)}}
h2 span{{color:#615c78;font-size:15px;font-weight:400}}
.blurb{{color:#a29db5;margin:0 0 20px;padding-left:17px;max-width:70ch;font-size:14.5px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(305px,1fr));gap:16px}}
.card{{background:#141221;border:1px solid #262336;border-top:3px solid var(--c);border-radius:12px;
 padding:17px 18px 15px;display:flex;flex-direction:column;transition:.16s}}
.card.hi{{background:#1d1934;border-color:var(--c);transform:translateY(-2px)}}
.card header{{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:9px}}
.ct{{font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--c);font-weight:700}}
.pick{{font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;background:#2a2542;color:#d9d3ee;
 padding:3px 8px;border-radius:20px;font-weight:700}}
.card h3{{margin:0;font-size:18.5px;letter-spacing:-.01em;line-height:1.25}}
.jp{{color:#6f6987;font-size:13px;margin:3px 0 11px}}
.th{{margin:0 0 13px;color:#c8c3d8;font-size:14.2px;flex:1}}
.hrs{{font-size:13.2px;color:#b8b2cc;border-top:1px solid #262336;padding-top:11px;margin-bottom:11px}}
.hrs span{{display:block;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:#615c78;margin-bottom:3px;font-weight:700}}
.badges{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:13px}}
.b{{font-size:11.5px;padding:3px 9px;border-radius:20px;font-weight:600}}
.b-f{{background:#1f3326;color:#8fe0a8}} .b-a{{background:#33202c;color:#f0a0c0}}
.b-s{{background:#1e2c38;color:#8fcfe8}} .b-n{{background:#242231;color:#7d7793}}
.links{{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:10px}}
.links a{{font-size:12.5px;text-decoration:none;color:#e9e6f0;background:#221f36;padding:6px 11px;border-radius:7px}}
.links a:hover{{background:var(--c);color:#0b0b12;font-weight:600}}
.addr{{font-size:11.5px;color:#57526b}}
.note{{background:#141221;border:1px solid #262336;border-radius:12px;padding:20px 22px;margin:0 0 40px;color:#a29db5;font-size:14px}}
.note h3{{margin:0 0 9px;color:#e9e6f0;font-size:15.5px}}
.note ol{{margin:9px 0 0;padding-left:20px}} .note li{{margin-bottom:7px}}
.card header{{position:relative}}
.x{{font:inherit;font-size:19px;line-height:1;cursor:pointer;background:none;border:0;color:#4a4560;
 padding:0 2px;margin-left:2px}}
.x:hover{{color:#ff4d6d}}
.card.gone{{opacity:.42}}
.card.gone h3,.card.gone .th{{text-decoration:line-through}}
.card.gone .x{{font-size:12.5px;color:#8fe0a8;font-weight:700;letter-spacing:.06em}}
.hidebar{{display:none;align-items:center;gap:12px;flex-wrap:wrap;background:#141221;border:1px solid #2b2740;
 border-radius:10px;padding:11px 15px;margin:0 0 26px;font-size:13.5px;color:#a29db5}}
.hidebar.show{{display:flex}}
.hidebar button{{font:inherit;font-size:13px;cursor:pointer;background:#221f36;color:#e9e6f0;
 border:1px solid #2b2740;padding:6px 12px;border-radius:7px}}
.hidebar button:hover{{background:#2f2a4a}}
.hidebar b{{color:#e9e6f0}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 30px}}
.filters button{{font:inherit;font-size:13.5px;cursor:pointer;background:#141221;color:#a29db5;
 border:1px solid #2b2740;padding:8px 14px;border-radius:20px}}
.filters button:hover{{background:#1c1930;color:#e9e6f0}}
.filters button.on{{background:#e9e6f0;color:#0b0b12;border-color:#e9e6f0;font-weight:600}}
.filters .flabel{{font-size:11px;letter-spacing:.13em;text-transform:uppercase;color:#615c78;
 font-weight:700;margin-right:2px}}
#fcount{{font-size:13px;color:#7d7793;margin-left:auto}}
section.hide,.card.hide{{display:none}}
.dl{{display:flex;flex-wrap:wrap;gap:9px;margin:0 0 14px}}
.dl a{{display:block;text-decoration:none;background:#221f36;color:#e9e6f0;padding:10px 15px;border-radius:9px;
 font-size:14px;font-weight:600;border:1px solid #2b2740}}
.dl a span{{display:block;font-size:11.5px;font-weight:400;color:#7d7793;margin-top:2px}}
.dl a:hover{{background:#2f2a4a}}
.note a{{color:#4cc9f0}}
.note code{{background:#221f36;padding:2px 6px;border-radius:4px;color:#c8c3d8;font-size:12.5px}}
@media(max-width:640px){{
 .wrap{{padding:0 14px 60px}}
 #map{{height:400px}}
 .grid{{grid-template-columns:1fr;gap:13px}}
 .nav a{{flex:1 1 auto}}
 h2{{font-size:20px}}
}}
footer{{color:#57526b;font-size:13px;border-top:1px solid #262336;padding-top:22px}}
.leaflet-popup-content-wrapper{{background:#1d1934;color:#e9e6f0;border-radius:10px}}
.leaflet-popup-tip{{background:#1d1934}}
.leaflet-popup-content{{margin:12px 14px;font-size:13.5px}}
.leaflet-popup-content b{{font-size:15px}}
.leaflet-popup-content a{{color:#4cc9f0}}
</style>
<div class="wrap">
<h1>Akihabara: <em>what all those signs actually say</em></h1>
<p class="sub">{len(d)} venues in and around Akihabara. Sorted by how committed the theme is, not by rating. Closed-down famous ones are stripped out (<b>Gundam Cafe</b>, <b>The Lock Up</b>, <b>Schatz Kiste</b>, <b>Granvania</b>, <b>N3331</b>, <b>Niku no Mansei</b>, <b>AKB48 Cafe</b> and the <b>Square Enix Cafe</b> are all gone, though Yelp and Google still list some of them).</p>
<p class="sub">Akihabara has <b>400+</b> concept cafes. These are the ones with a theme you could describe to someone: a hospital, a prison, a vampire parlour, a bathhouse, an android factory, a detective agency. Filter by what you actually want, and tap <b>&times;</b> on anything you've done or don't fancy &mdash; it stays gone on your phone. <a href="https://emersonspartz.github.io/ueno-guide/">Ueno guide is here &rarr;</a></p>
<div id="map"></div>
<div class="legend">{legend}</div>
<div class="nav">{secnav}</div>
<div class="filters">
<span class="flabel">Show only</span>
<button data-f="food">Serves food</button>
<button data-f="booze">Alcohol</button>
<button data-f="shisha">Shisha</button>
<button data-f="late">Open past midnight</button>
<button data-f="pick">Top picks</button>
<button data-f="reset" class="on">All {len(d)}</button>
<span id="fcount"></span>
</div>
<div class="hidebar" id="hidebar">
<span>You've removed <b id="hidn">0</b>. They stay removed on this phone.</span>
<button id="toggleHidden">Show them</button>
<button id="restoreAll">Restore all</button>
</div>
<div class="note"><h3>Get these as pins in your own Google Maps</h3>
<p style="margin:0 0 12px">Easiest on a laptop, then it syncs to your phone. Grab a file:</p>
<div class="dl"><a href="akihabara-map.kml" download>Download KML <span>pre-grouped by category</span></a><a href="akihabara-google-my-maps-import.csv" download>Download CSV <span>full data, all columns</span></a></div>
<ol>
<li>Open <a href="https://www.google.com/mymaps" target="_blank" rel="noopener">google.com/mymaps</a> → <b>Create a new map</b>.</li>
<li><b>Import</b> → drop in the file you just downloaded.</li>
<li><b>KML:</b> nothing else to do, it arrives grouped into folders by category.<br><b>CSV:</b> it asks which columns to position by — tick <b>Latitude</b> and <b>Longitude</b>; for the title column pick <b>Name</b>. Then <b>Group places by</b> → <b>Category</b> to colour the pins.</li>
</ol>
<p style="margin:12px 0 0">It then shows up under <b>Saved → Maps</b> in the Google Maps phone app, pin by pin, with hours and theme in each pin. Or just use the map above and tap <b>Google Maps</b> on any card for directions.</p></div>
{"".join(body_secs)}
<footer>Built 2026-08-30. Concafe hours move around constantly and small shops close without notice, so treat evening hours as approximate and check the shop's X account the day of. Concafes in particular close with no notice &mdash; there was a wave of closures across Akiba through 2026 &mdash; so if you find a shutter where a card says there's a shop, hit <b>&times;</b> and it will stop showing up. <b>On the map links:</b> every pin is placed from the street address using the Japanese government geocoder, and all {len(d)} were checked by reverse-geocoding the coordinates back to an address. <b>Walk here</b> navigates to those exact coordinates, so it cannot send you to the wrong place. <b>Look up shop</b> searches the shop name centred on that spot &mdash; useful for the shop card and photos, but a very generic name can still match the wrong business, so trust <b>Walk here</b> for getting there. The Kanda historic restaurants, the curry shops and the arch developments are the reliable ones. Pins are placed from the street address, so they are accurate to the building, not the floor: almost everything here is on the 3rd to 8th floor of a narrow building, and the sign at street level is the only clue.</footer>
</div>
<script>
const P = {json.dumps(pins, ensure_ascii=False)};
const map = L.map('map',{{scrollWheelZoom:false}});
L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',
 {{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}}).addTo(map);
map.fitBounds(L.latLngBounds(P.map(p=>[p.lat,p.lng])).extend([35.69847,139.77313]),{{padding:[45,45],maxZoom:17}});
L.marker([35.69847,139.77313],{{icon:L.divIcon({{className:'',iconSize:[13,13],
 html:'<div style="width:13px;height:13px;border-radius:50%;background:#fff;border:3px solid #0b0b12;box-shadow:0 0 0 2px #fff"></div>'}})}})
 .addTo(map).bindPopup('<b>Akihabara Station</b>');
const ms = {{}};
P.forEach(p=>{{
 const m = L.circleMarker([p.lat,p.lng],{{radius:8,color:'#0b0b12',weight:2,fillColor:p.c,fillOpacity:1}}).addTo(map);
 m.bindPopup('<b>'+p.n+'</b><br><span style="color:#a29db5">'+p.jp+'</span><br><span style="color:'+p.c+'">'+p.cat+'</span><br>'+p.h+'<br><a href="'+p.g+'" target="_blank">Walk here</a> &middot; <a href="'+p.gl+'" target="_blank">Look up shop</a>');
 m.on('click',()=>{{document.querySelectorAll('.card').forEach(c=>c.classList.remove('hi'));
   const el=document.getElementById('c'+p.i); el.classList.add('hi');
   el.scrollIntoView({{behavior:'smooth',block:'center'}});}});
 ms[p.i]=m;
}});
const KEY='akiba-hidden-v1';
let hidden=new Set(), showHidden=false;
try{{ hidden=new Set(JSON.parse(localStorage.getItem(KEY)||'[]')); }}catch(e){{ hidden=new Set(); }}
function save(){{ try{{ localStorage.setItem(KEY,JSON.stringify([...hidden])); }}catch(e){{}} }}

const active = new Set();
const btns = document.querySelectorAll('.filters button');
function apply(){{
 let shown = 0;
 document.querySelectorAll('.card').forEach(c=>{{
  const isHidden = hidden.has(c.dataset.id);
  const passes = [...active].every(k=>c.dataset[k]==='1');
  const ok = passes && (!isHidden || showHidden);
  c.classList.toggle('hide', !ok);
  c.classList.toggle('gone', isHidden);
  const xb = c.querySelector('.x');
  if(xb) xb.innerHTML = isHidden ? 'Restore' : '&times;';
  if(ok && !isHidden) shown++;
  const m = ms[c.dataset.i];
  if(m){{ (ok && !isHidden) ? m.addTo(map) : map.removeLayer(m); }}
 }});
 document.querySelectorAll('section[data-sec]').forEach(sec=>{{
  const vis = sec.querySelectorAll('.card:not(.hide):not(.gone)').length;
  sec.classList.toggle('hide', vis===0 && !(showHidden && sec.querySelector('.card:not(.hide)')));
  const n = sec.querySelector('[data-count]'); if(n) n.textContent = vis;
 }});
 document.querySelectorAll('.nav a').forEach(a=>{{
  const sec = document.querySelector(a.getAttribute('href'));
  a.style.display = (sec && sec.classList.contains('hide')) ? 'none' : '';
  const b = a.querySelector('[data-navcount]');
  if(b && sec) b.textContent = sec.querySelectorAll('.card:not(.hide):not(.gone)').length;
 }});
 document.getElementById('fcount').textContent =
   (active.size || hidden.size) ? shown + ' of ' + P.length + ' shown' : '';
 document.getElementById('hidn').textContent = hidden.size;
 document.getElementById('hidebar').classList.toggle('show', hidden.size>0);
 document.getElementById('toggleHidden').textContent = showHidden ? 'Hide them again' : 'Show them';
 btns.forEach(b=>b.classList.toggle('on',
   b.dataset.f==='reset' ? active.size===0 : active.has(b.dataset.f)));
}}
btns.forEach(b=>b.addEventListener('click',()=>{{
 const k = b.dataset.f;
 if(k==='reset') active.clear();
 else active.has(k) ? active.delete(k) : active.add(k);
 apply();
}}));
document.querySelectorAll('.card .x').forEach(b=>b.addEventListener('click',ev=>{{
 ev.stopPropagation();
 const c = b.closest('.card'), id = c.dataset.id;
 hidden.has(id) ? hidden.delete(id) : hidden.add(id);
 save(); apply();
}}));
document.getElementById('toggleHidden').addEventListener('click',()=>{{ showHidden=!showHidden; apply(); }});
document.getElementById('restoreAll').addEventListener('click',()=>{{
 hidden.clear(); showHidden=false; save(); apply();
}});
apply();

document.querySelectorAll('.card').forEach(c=>{{
 c.addEventListener('mouseenter',()=>{{const m=ms[c.dataset.i]; if(m) m.setRadius(13);}});
 c.addEventListener('mouseleave',()=>{{const m=ms[c.dataset.i]; if(m) m.setRadius(8);}});
}});
</script></body></html>'''
open('index.html','w',encoding='utf-8').write(HTML)
print("ok", len(d), "venues")
