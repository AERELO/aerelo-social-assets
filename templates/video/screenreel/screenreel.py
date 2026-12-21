"""Screen reels: real product screenshots in a phone, with taps, captions, music and an AERELO end card.

A reel is a JSON spec (see specs/). Each scene shows one real screenshot (390x844 CSS at 3x) in the phone,
optionally with a tap point (CSS px, from the capture script), a caption, a slow zoom, and a slide-in transition.

  python3 screenreel.py specs/r1-book-a-fade.json --check 1.0 6.5 18   # stills only, for review
  python3 screenreel.py specs/r1-book-a-fade.json                       # full render -> out/<name>.mp4

Nothing here generates images or calls a paid API. Screens must be real captures; dashboards carry a demo badge.
"""
import json, os, pathlib, subprocess, sys, shutil
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
FONTS = REPO / "tools/social/node_modules/@fontsource"
LOGO = REPO / "brand/logo/aerelo-mark-small-light.svg"
FPS = 30
CHROME = next((c for c in (os.environ.get("CHROME"), "/usr/bin/google-chrome", "/opt/pw-browsers/chromium") if c and os.path.isfile(c)), None)

PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Jost;font-weight:300;src:url('%(f)s/jost/files/jost-latin-300-normal.woff2')}
@font-face{font-family:Outfit;font-weight:300;src:url('%(f)s/outfit/files/outfit-latin-300-normal.woff2')}
@font-face{font-family:Outfit;font-weight:400;src:url('%(f)s/outfit/files/outfit-latin-400-normal.woff2')}
@font-face{font-family:'DM Mono';font-weight:400;src:url('%(f)s/dm-mono/files/dm-mono-latin-400-normal.woff2')}
html,body{margin:0;background:#000}
#c{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Outfit;color:#F4F9F9;
   background:radial-gradient(120%% 70%% at 50%% 38%%,%(bg2)s 0%%,%(bg)s 70%%)}
.cap{position:absolute;left:80px;right:80px;top:250px;text-align:center;font-family:Jost;font-weight:300;font-size:76px;line-height:1.06;letter-spacing:-.01em;opacity:0}
.cap b{font-weight:300;color:#F5C13A}
.kick{position:absolute;left:0;right:0;top:196px;text-align:center;font-family:'DM Mono';font-size:26px;letter-spacing:.22em;text-transform:uppercase;color:#A9B2B4;opacity:0}
#phone{position:absolute;left:%(px)spx;top:%(py)spx;width:%(pw)spx;height:%(ph)spx;border-radius:74px;background:#0b0d0d;
   box-shadow:0 0 0 3px #2a3030,0 60px 120px rgba(0,0,0,.55);transform-origin:50%% 40%%}
#scr{position:absolute;left:18px;top:18px;right:18px;bottom:18px;border-radius:58px;overflow:hidden;background:#fff}
#scr img{position:absolute;left:0;top:0;width:100%%;height:100%%;object-fit:cover;object-position:top;will-change:transform}
.tap{position:absolute;width:120px;height:120px;margin:-60px 0 0 -60px;border-radius:50%%;border:6px solid #F5C13A;opacity:0}
.dot{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%%;background:rgba(18,21,21,.28);border:3px solid rgba(255,255,255,.85);opacity:0}
#badge{position:absolute;left:0;right:0;top:%(by)spx;text-align:center}
#badge span{display:inline-block;font-family:'DM Mono';font-size:24px;letter-spacing:.12em;text-transform:uppercase;padding:12px 26px;border-radius:40px;
   background:rgba(244,249,249,.10);border:1px solid rgba(244,249,249,.25);color:#E6EBEB}
#end{position:absolute;inset:0;background:%(bg)s;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
#end img{width:300px}
#end .nm{font-family:Outfit;font-weight:300;font-size:44px;letter-spacing:.34em;margin:26px 0 0 .34em;text-transform:uppercase}
#end .tg{font-family:Jost;font-weight:300;font-size:46px;color:#A9B2B4;margin-top:22px;height:60px}
#end .cta{margin-top:70px;padding:0 54px;height:104px;line-height:104px;border-radius:52px;background:#F5C13A;color:#121515;font-size:40px;font-weight:400}
#end .sub{margin-top:30px;font-family:'DM Mono';font-size:24px;letter-spacing:.16em;color:#A9B2B4;text-transform:uppercase}
</style></head><body><div id="c">
<div class="kick" id="kick"></div><div id="caps"></div>
<div id="phone"><div id="scr"></div></div>
<div id="badge"><span></span></div>
<div id="end"><img src="%(logo)s"><div class="nm">Aerelo</div><div class="tg" id="tg"></div><div class="cta" id="cta"></div><div class="sub" id="esub"></div></div>
</div><script>
const S=%(spec)s;
const cl=x=>Math.max(0,Math.min(1,x)),eo=p=>1-Math.pow(1-p,3),eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const scr=document.getElementById('scr'),phone=document.getElementById('phone'),caps=document.getElementById('caps');
const PW=%(pw)s-36, K=PW/390;   // CSS px of the capture -> px in the phone
document.querySelector('#badge span').textContent=S.badge||'';
document.getElementById('kick').textContent=S.kicker||'';
document.getElementById('cta').textContent=S.end.cta; document.getElementById('esub').textContent=S.end.sub||'';
S.scenes.forEach((s,i)=>{
  s.img=document.createElement('img'); s.img.src=s.src; scr.appendChild(s.img);
  if(s.tap){s.ring=document.createElement('div');s.ring.className='tap';s.dot=document.createElement('div');s.dot.className='dot';
    [s.ring,s.dot].forEach(e=>{e.style.left=(s.tap[0]*K)+'px';e.style.top=(s.tap[1]*K)+'px';scr.appendChild(e)})}
});
S.captions.forEach(c=>{c.el=document.createElement('div');c.el.className='cap';c.el.innerHTML=c.text;caps.appendChild(c.el)});
function setT(t){
  const n=S.scenes.length;
  S.scenes.forEach((s,i)=>{
    const t0=s.at, t1=i+1<n?S.scenes[i+1].at:S.end.at, tr=s.slide===false?0:.38;
    let x=0,op=1;
    if(t<t0){op=0} else if(i>0 && t<t0+tr){x=(1-eio(cl((t-t0)/tr)))*100}
    if(i+1<n && t>=t1+.38) op=0;
    const nx=i+1<n?S.scenes[i+1]:null;
    if(nx && t>=t1 && nx.slide!==false){x=-eio(cl((t-t1)/.38))*30}
    const z=s.zoom?1+(s.zoom.to-1)*eio(cl((t-s.zoom.t0)/s.zoom.d)):1, oy=s.zoom?s.zoom.y:40, ox=s.zoom&&s.zoom.x!=null?s.zoom.x:50;
    const pan=s.pan?-s.pan.px*K*eio(cl((t-t0)/s.pan.d)):0;
    s.img.style.opacity=op; s.img.style.zIndex=i;
    s.img.style.transformOrigin=ox+'%% '+oy+'%%'; s.img.style.transform=`translateX(${x}%%) translateY(${pan}px) scale(${z})`;
    if(s.tap){const tt=s.tap[2], p=cl((t-tt+.25)/.25), q=cl((t-tt)/.55);
      s.dot.style.opacity=(t>=tt-.25&&t<tt+.45&&op)?Math.min(p,1-cl((t-tt-.2)/.25)):0; s.dot.style.zIndex=n+1;
      s.dot.style.transform=`scale(${t<tt?1:.82})`;
      s.ring.style.opacity=(t>=tt&&op)?(1-q)*.95:0; s.ring.style.transform=`scale(${.4+q*1.1})`; s.ring.style.zIndex=n+2;}
  });
  S.captions.forEach(c=>{const a=cl((t-c.at)/.45),b=cl((t-c.out)/.3);c.el.style.opacity=eo(a)*(1-b);
    c.el.style.transform=`translateY(${(1-eo(a))*30}px)`});
  const k=document.getElementById('kick'); k.style.opacity=S.kicker?cl((t-.1)/.4)*(1-cl((t-S.end.at+.4)/.3)):0;
  const ph=S.phoneZoom; const pz=ph?1+(ph.to-1)*eio(cl((t-ph.t0)/ph.d)):1; phone.style.transform=`scale(${pz})`;
  document.getElementById('badge').style.opacity=1-cl((t-S.end.at+.4)/.3);
  const e=cl((t-S.end.at)/.5); document.getElementById('end').style.opacity=e;
  const tag='Above the ordinary.', nch=Math.floor(cl((t-S.end.at-.9)/1.1)*tag.length); document.getElementById('tg').textContent=tag.slice(0,nch);
  const ca=cl((t-S.end.at-2.0)/.5); const cta=document.getElementById('cta'); cta.style.opacity=ca; cta.style.transform=`translateY(${(1-eo(ca))*40}px)`;
  document.getElementById('esub').style.opacity=cl((t-S.end.at-2.4)/.5);
}
setT(0);
</script></body></html>"""


def build_html(spec, out_dir):
    spec = dict(spec)
    base = pathlib.Path(spec["_dir"])
    for s in spec["scenes"]:
        s["src"] = (base / s["src"]).resolve().as_uri()
    pw = spec.get("phone_w", 590); ph = int((pw - 36) * 844 / 390) + 36
    vals = dict(f=FONTS.resolve().as_uri(), logo=LOGO.resolve().as_uri(), spec=json.dumps(spec),
                bg=spec.get("bg", "#121515"), bg2=spec.get("bg2", "#1d2a2c"),
                pw=pw, ph=ph, px=(1080 - pw) // 2, py=spec.get("phone_y", 520), by=spec.get("badge_y", 452))
    html = out_dir / "reel.html"; html.write_text(PAGE % vals)
    return html


def render(spec_path, check=None):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    spec["_dir"] = str(pathlib.Path(spec_path).resolve().parent)
    name = spec["name"]; dur = spec["duration"]
    out = HERE / "out" / name; out.mkdir(parents=True, exist_ok=True)
    html = build_html(spec, out)
    with sync_playwright() as p:
        kw = {"executable_path": CHROME} if CHROME else {}
        b = p.chromium.launch(args=["--allow-file-access-from-files", "--no-sandbox"], **kw)
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(html.as_uri()); pg.wait_for_timeout(1200); pg.evaluate("document.fonts.ready")
        if check:
            for t in check:
                pg.evaluate(f"setT({t})"); pg.screenshot(path=str(out / f"chk_{t:05.2f}.jpg"), type="jpeg", quality=88)
            b.close(); return out
        fr = out / "frames"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
        for i in range(int(round(FPS * dur))):
            pg.evaluate(f"setT({i / FPS})"); pg.screenshot(path=str(fr / f"f_{i:04d}.jpg"), type="jpeg", quality=92)
        b.close()
    subprocess.run([sys.executable, str(HERE / "screenmusic.py"), str(spec_path), str(out / "music.wav")], check=True)
    mp4 = out / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "f_%04d.jpg"), "-i", str(out / "music.wav"),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    shutil.rmtree(fr)
    return mp4


if __name__ == "__main__":
    a = sys.argv[1:]
    chk = [float(x) for x in a[a.index("--check") + 1:]] if "--check" in a else None
    print(render(a[0], chk))
