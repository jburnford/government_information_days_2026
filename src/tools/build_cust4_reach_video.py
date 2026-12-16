#!/usr/bin/env python3
"""Animated MP4: every place the CUST 4 import ledgers name, every fifth year, 1810-1895 (work in progress).

This shows reach, not size. A line from a place to London means the ledger for that year names the place as
an origin of goods imported into Britain. It says nothing about how much came from there: the values are not
used, because the ledgers change their measure of value twice (official value at fixed rates to 1855, computed
real value to 1870, value declared by importers from 1875), and the animation would otherwise invite a comparison
the figures cannot bear.

Source: spark-drive-archive/layer2_llm/cust4/cust4_observations.tsv.gz (the ledgers as read by Gemini Neon),
entry lines only (row_kind == 'entry'; totals, abstracts and repeated lines left out). Each printed origin is
joined to its place in cust4_origins.tsv (Wikidata item and coordinate); origins linked as 'total', 'not_place'
or 'unresolved' (for example "United Kingdom", "Prize Goods", "Ports within the Mediterranean") are left out.
A place is one point, so a line shows who is named, not the sea route.

Years: every fifth year, 1810 to 1895 (all eighteen are read, and none is one of the partly transcribed years
1841, 1847, 1867 and 1887 listed in curated_cust4_ledger_files.tsv; the panel would say so if one were).

Usage: python3 build_cust4_reach_video.py [--frames-dir DIR] [--still SECONDS]
"""
import argparse, collections, csv, gzip, json, pathlib, re, subprocess, sys

csv.field_size_limit(10 ** 9)
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
CUST4 = pathlib.Path('/home/jic823/spark-drive-archive/layer2_llm/cust4')
PARTIAL = {1841, 1847, 1867, 1887}
STEP_YEARS = list(range(1810, 1896, 5))
LONDON = [51.507, -0.128]

ap = argparse.ArgumentParser()
ap.add_argument('--frames-dir', default='/tmp/cust4_reach_frames')
ap.add_argument('--still', type=float, help='render one PNG at this many seconds and stop')
args = ap.parse_args()


def norm(s):
    s = s.lower().replace('&', ' and ')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', s)).strip()


origins = {r['origin_key']: r for r in csv.DictReader(open(CUST4 / 'cust4_origins.tsv'), delimiter='\t')}
named = collections.defaultdict(set)      # year -> place ids
meta, lines, unmatched = {}, collections.Counter(), collections.Counter()
for r in csv.DictReader(gzip.open(CUST4 / 'cust4_observations.tsv.gz', 'rt'), delimiter='\t'):
    if r['row_kind'] != 'entry': continue
    o = origins.get(norm(r['origin_as_printed']))
    if not o:
        unmatched[r['origin_as_printed']] += 1; continue
    lines[o['link']] += 1
    if o['link'] != 'place' or not o['lat']: continue
    y = int(r['year'])
    named[y].add(o['place_id'])
    meta[o['place_id']] = (o['place_label'], float(o['lat']), float(o['lon']))

assert all(y in named for y in STEP_YEARS), [y for y in STEP_YEARS if y not in named]
YEARS = STEP_YEARS
meta = {p: m for p, m in meta.items() if any(p in named[y] for y in YEARS)}
print(f'{len(YEARS)} years, {YEARS[0]}-{YEARS[-1]}; {len(meta)} places')
print('entry lines by link:', dict(lines), '; unmatched lines:', sum(unmatched.values()))
print('places by year:', {y: len(named[y]) for y in YEARS})

order = sorted(meta, key=lambda p: (min(y for y in YEARS if p in named[y]), meta[p][0]))
places = [{'id': p, 'label': meta[p][0], 'lat': meta[p][1], 'lon': meta[p][2],
           'on': [1 if p in named[y] else 0 for y in YEARS]} for p in order]
with open(SRC / 'data' / 'cu-reach-places.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['place_id', 'label', 'lat', 'lon', 'years_named'])
    for p in places:
        w.writerow([p['id'], p['label'], p['lat'], p['lon'], ' '.join(str(y) for y, on in zip(YEARS, p['on']) if on)])

HTML = r"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
 html,body{margin:0;width:1280px;height:720px;background:#070d16;overflow:hidden;font-family:system-ui,sans-serif}
 #map{width:1280px;height:720px;background:#070d16}
 #cv{position:absolute;top:0;left:0;z-index:500;pointer-events:none}
 #hud{position:absolute;z-index:1000;top:22px;left:34px;color:#f3e7c9;text-shadow:0 2px 10px #000}
 #hud h1{margin:0;font-size:30px;color:#ffd98a;letter-spacing:.3px;font-family:Georgia,serif}
 #hud p{margin:6px 0 0;font-size:15.5px;color:#dfe7ef;max-width:520px;line-height:1.35}
 #panel{position:absolute;z-index:1000;bottom:22px;left:34px;color:#fff;text-shadow:0 2px 8px #000}
 #panel .y{font-size:60px;font-weight:800;color:#ffd98a;line-height:1;font-variant-numeric:tabular-nums}
 #panel .n{margin-top:6px;font-size:18px;color:#dfe7ef}
 #panel .part{margin-top:4px;font-size:14px;color:#ffb38a;min-height:18px}
 #credit{position:absolute;z-index:1000;top:14px;right:16px;color:#8493a5;font-size:12px;text-align:right;line-height:1.4}
 .leaflet-control-attribution{display:none}
</style></head><body>
<div id="hud"><h1>Britain's Imports, 1810&ndash;1895</h1>
 <p>Every place the customs ledgers name as a source of goods imported into Britain, every fifth year.
 A line means the place is named that year; it does not show how much came from it.</p></div>
<div id="panel"><div class="y" id="yr"></div><div class="n" id="nn"></div><div class="part" id="pt"></div></div>
<div id="credit">The National Archives, CUST 4 import ledgers, read by Gemini Neon &middot; a place is one point, not a route<br>
 every fifth year shown &middot; work in progress &middot; Basemap &copy; Esri</div>
<div id="map"></div><canvas id="cv"></canvas>
<script>
const P=__PLACES__, YEARS=__YEARS__, PARTIAL=__PARTIAL__, HUB=__HUB__, W=1280, H=720;
const map=L.map('map',{zoomControl:false,attributionControl:false,zoomSnap:0}).setView([22,12],2.32);
const tiles=L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}',{maxZoom:8}).addTo(map);
const cv=document.getElementById('cv'); cv.width=W; cv.height=H; const ctx=cv.getContext('2d');
function rnd(a,b){let x=Math.sin(a*127.1+b*311.7)*43758.5453; return x-Math.floor(x);}
let HP=null, GEO=null;
function setup(){
 const h=map.latLngToContainerPoint(HUB); HP=[h.x,h.y];
 GEO=P.map(p=>{const q=map.latLngToContainerPoint([p.lat,p.lon]); const dx=q.x-HP[0],dy=q.y-HP[1],len=Math.hypot(dx,dy)||1;
   const lift=Math.min(len*0.18,110), mx=(HP[0]+q.x)/2,my=(HP[1]+q.y)/2;
   const s=dx>=0?1:-1;   // bow every arc upward-outward so lines to the same side do not cross back
   return {x:q.x,y:q.y,len:len, c:[mx+s*dy/len*lift, my-s*dx/len*lift]};});
}
function bez(a,c,b,t){const u=1-t; return [u*u*a[0]+2*u*t*c[0]+t*t*b[0], u*u*a[1]+2*u*t*c[1]+t*t*b[1]];}
window.renderFrame=function(yf,t){
 if(!GEO) setup();
 const k0=Math.max(0,Math.min(YEARS.length-1,Math.floor(yf))), k1=Math.min(YEARS.length-1,k0+1); let f=yf-k0; f=f*f*(3-2*f);
 ctx.clearRect(0,0,W,H);
 P.forEach((p,i)=>{ const a=p.on[k0]*(1-f)+p.on[k1]*f; if(a<=0.01) return; const g=GEO[i];
  ctx.strokeStyle='rgba(140,180,225,'+(0.22*a)+')'; ctx.lineWidth=1;
  ctx.beginPath(); ctx.moveTo(g.x,g.y); ctx.quadraticCurveTo(g.c[0],g.c[1],HP[0],HP[1]); ctx.stroke();
  ctx.fillStyle='rgba(255,224,160,'+(0.85*a)+')';
  for(let j=0;j<3;j++){ const pos=(rnd(i,j)+j/3+t*70/Math.max(g.len,60))%1; const q=bez([g.x,g.y],g.c,HP,pos);
   ctx.beginPath(); ctx.arc(q[0],q[1],1.7,0,7); ctx.fill(); }
 });
 P.forEach((p,i)=>{ const a=p.on[k0]*(1-f)+p.on[k1]*f; if(a<=0.01) return; const g=GEO[i];
  ctx.globalAlpha=a; ctx.beginPath(); ctx.fillStyle='rgba(255,138,92,0.95)'; ctx.strokeStyle='rgba(20,12,8,0.7)'; ctx.lineWidth=0.8;
  ctx.arc(g.x,g.y,3.4,0,7); ctx.fill(); ctx.stroke(); ctx.globalAlpha=1; });
 ctx.beginPath(); ctx.fillStyle='rgba(255,217,138,0.22)'; ctx.arc(HP[0],HP[1],15,0,7); ctx.fill();
 ctx.beginPath(); ctx.fillStyle='#ffd98a'; ctx.strokeStyle='#fff6dc'; ctx.lineWidth=1.5; ctx.arc(HP[0],HP[1],7,0,7); ctx.fill(); ctx.stroke();
 ctx.font='700 14px system-ui,sans-serif'; ctx.lineWidth=3.5; ctx.strokeStyle='rgba(5,10,18,0.9)'; const cw=ctx.measureText('LONDON').width;
 ctx.strokeText('LONDON',HP[0]-cw/2,HP[1]-15); ctx.fillStyle='#ffe7ae'; ctx.fillText('LONDON',HP[0]-cw/2,HP[1]-15);
 const k=f<0.5?k0:k1, y=YEARS[k]; let n=0; P.forEach(p=>{n+=p.on[k];});
 document.getElementById('yr').textContent=y;
 document.getElementById('nn').textContent=n+' places named';
 document.getElementById('pt').textContent=PARTIAL.includes(y)?'Partly transcribed: some countries missing':'';
};
let loaded=false; tiles.on('load',()=>{loaded=true;});
map.whenReady(()=>{ const go=()=>{ if(!loaded){setTimeout(go,200);return;} setup(); window.renderFrame(0,0); window.__ready=true; }; setTimeout(go,600); });
</script></body></html>"""

html = (HTML.replace('__PLACES__', json.dumps(places)).replace('__YEARS__', json.dumps(YEARS))
        .replace('__PARTIAL__', json.dumps(sorted(PARTIAL))).replace('__HUB__', json.dumps(LONDON)))
fd = pathlib.Path(args.frames_dir); fd.mkdir(parents=True, exist_ok=True)
anim = fd / 'cust4_reach_anim.html'
anim.write_text(html)

from playwright.sync_api import sync_playwright
FPS = 24
HOLD, MOVE, INTRO, OUTRO = 1.6, 0.8, 1.5, 4.0          # seconds per year held, per transition


def yf_at(sec):
    s = sec - INTRO
    if s <= 0: return 0.0
    k, r = divmod(s, HOLD + MOVE)
    k = int(k)
    if k >= len(YEARS) - 1: return float(len(YEARS) - 1)
    return k + (0.0 if r < HOLD else (r - HOLD) / MOVE)


DUR = INTRO + (len(YEARS) - 1) * (HOLD + MOVE) + HOLD + OUTRO
secs = [args.still] if args.still is not None else [k / FPS for k in range(int(DUR * FPS))]
for f in fd.glob('f*.png'): f.unlink()
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
    pg.goto(anim.as_uri()); pg.wait_for_function('window.__ready===true', timeout=60000); pg.wait_for_timeout(1500)
    for k, s in enumerate(secs):
        pg.evaluate(f'window.renderFrame({yf_at(s)},{s})')
        pg.screenshot(path=str(fd / (f'still_{s:g}.png' if args.still is not None else f'f{k:05d}.png')))
    b.close()
if args.still is not None: sys.exit()
print('rendered', len(secs), 'frames,', round(DUR, 1), 'seconds')
out = SRC / 'videos' / 'cu-reach.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(fd / 'f%05d.png'),
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', str(out)], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(fd / f'f{len(secs) - 1:05d}.png'), '-q:v', '3',
                str(SRC / 'images' / 'cu-reach-poster.jpg')], check=True)
print('wrote', out)
