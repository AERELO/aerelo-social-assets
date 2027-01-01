"""Screen-first layouts and the "studio" carousel style (content engine, Dec 2026).

These exist so posts stop looking like one template: real product screens are the hero, and the text works around them.
All copy is real HTML; screenshots are <img data-art> with object-fit, never stretched.

Layouts (any style):
  screen-cover  hook + a large device that bleeds off the bottom edge          (artwork, device?, badge?)
  annotate      a device with numbered gold pins, and the notes beside it      (artwork, pins[{x,y,text}], badge?)
  split         before/after or this-vs-that, two panels                      (left{label,text|asset}, right{...})
  flow          2-4 phones in a row, one step under each                      (screens[asset ids], steps[text])
  browser       a desktop screenshot in a browser frame, title above          (artwork, url?, badge?)
  bignum        one huge number and what it means                             (number, caption, source?)
  versus        "A or B?" two cards, for polls and comments                   (left{label,text}, right{...})
  quote         one big line in quotes (an owner's DM, a customer question)   (quote, by?)
  photo         full-bleed real photo or site screen, little or no text        (artwork, headline?, sub?, badge?)
  poster        2-6 huge words as the image                                   (headline, kicker?, sub?, footer?)

Style "studio": no orbit line. Continuity is a gold progress rail at the bottom of every slide and a fixed top bar
(series name left, wordmark right). cover / content / close / single / stat get studio versions too.
"""
from __future__ import annotations

import layouts as L

GOLD = "#F5C13A"
LIGHT = L.LIGHT_THEMES


def esc(s) -> str:
    return L.esc(s)


def _panel(ctx) -> str:
    fixed = {"mist": "#FFFFFF", "paper": "#FFFFFF", "teal": "#0A7581", "black": "#151919", "night": "#1A1F1F"}
    if ctx["theme"] in fixed:
        return fixed[ctx["theme"]]
    return "rgba(255,255,255,.72)" if ctx["theme"] in LIGHT else "rgba(255,255,255,.07)"


def _shadow(ctx, k=1.0) -> str:
    return f"0 {round(30*k)}px {round(70*k)}px rgba(0,0,0,{'.16' if ctx['theme'] in LIGHT else '.5'})"


def _img(url, focus="50% 0%", fit="cover") -> str:
    return (f'<img data-art="1" src="{url}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:{fit};'
            f'object-position:{focus};display:block">') if url else ""


def _badge(text, ctx, pos="left:18px;top:18px") -> str:
    if not text:
        return ""
    return (f'<div style="position:absolute;{pos};z-index:3;{L.mono("#F4F9F9", 17)};letter-spacing:.12em;background:rgba(12,32,39,.82);'
            f'padding:9px 14px;border-radius:30px">{esc(text)}</div>')


def phone(url, w, ctx, focus="50% 0%", badge=None, extra="") -> str:
    h = round(w * 2.165)
    frame = "#0C2027" if ctx["theme"] in LIGHT else "#2B3333"
    r = round(w * .15)
    return (f'<div style="position:relative;flex:none;width:{w}px;height:{h}px;border-radius:{r}px;background:{frame};padding:{max(8, round(w*.03))}px;'
            f'box-sizing:border-box;box-shadow:{_shadow(ctx)}">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:{r - 8}px;overflow:hidden;background:#fff">'
            f'{_img(url, focus)}{extra}</div>{_badge(badge, ctx, "left:50%;transform:translateX(-50%);bottom:-22px;white-space:nowrap")}</div>')


def browser(url, w, h, ctx, addr="", focus="50% 0%", badge=None, extra="") -> str:
    light = ctx["theme"] in LIGHT
    bar = "#E7ECEC" if light else "#2B3333"
    dot = "#B7C2C3" if light else "#4A5555"
    pill = (f'<div style="margin-left:18px;flex:1;height:30px;border-radius:15px;background:{"#FFFFFF" if light else "#1C2222"};'
            f'{L.mono("#6B7B80" if light else "#A9B2B4", 15)};letter-spacing:.06em;text-transform:none;display:flex;align-items:center;'
            f'padding:0 16px;overflow:hidden;white-space:nowrap">{esc(addr)}</div>') if addr else '<div style="flex:1"></div>'
    return (f'<div style="position:relative;flex:none;width:{w}px;height:{h}px;border-radius:18px;overflow:hidden;background:{bar};'
            f'box-shadow:{_shadow(ctx)}"><div style="height:48px;display:flex;align-items:center;padding:0 18px;gap:9px">'
            + "".join(f'<span style="width:13px;height:13px;border-radius:50%;background:{dot}"></span>' for _ in range(3))
            + pill + f'</div><div style="position:absolute;left:0;right:0;top:48px;bottom:0;background:#fff">{_img(url, focus)}{extra}</div>'
            + _badge(badge, ctx, "right:18px;bottom:18px") + '</div>')


def device(s, ctx, url, w, h=None, extra="") -> str:
    a = s.get("artwork") or {}
    if s.get("device", "phone") == "browser":
        return browser(url, w, h or round(w * .66), ctx, s.get("url", ""), a.get("focus", "50% 0%"), s.get("badge"), extra)
    return phone(url, w, ctx, a.get("focus", "50% 0%"), s.get("badge"), extra)


# ---- the studio frame: top bar + progress rail ---------------------------------------------------
def top(s, ctx, t) -> str:
    series = s.get("label") or ctx.get("series") or ""
    if ctx.get("style") != "studio":
        return L._top(s, ctx, t)
    return (f'<div style="position:relative;display:flex;align-items:center;justify-content:space-between;height:40px">'
            f'<div style="{L.mono(t["lab"], 22)}">{esc(series)}</div>'
            f'<div style="display:flex;align-items:center;gap:14px"><div style="{L.mono(t["lab"], 20)}">'
            f'{"" if ctx["n"] == 1 else str(ctx["i"] + 1).zfill(2) + "/" + str(ctx["n"]).zfill(2)}</div><img src="{ctx["logo_url"]}" style="height:40px;display:block"></div></div>')


def rail(ctx, t) -> str:
    if ctx.get("style") != "studio":
        return L.foot(t, "", ctx["logo_url"])
    n, i = ctx["n"], ctx["i"]
    if n == 1:
        return ""
    segs = "".join(f'<div style="flex:1;height:6px;border-radius:3px;background:{t.get("gold", GOLD) if k <= i else t["rule"]}"></div>' for k in range(n))
    return f'<div style="position:relative;display:flex;gap:8px;margin-top:20px">{segs}</div>'


def hook(text) -> str:
    """Headline text with *stars* marking the one gold (or teal on light) accent phrase."""
    out = []
    for k, part in enumerate(str(text).split("*")):
        out.append(f'<span class="acc">{esc(part)}</span>' if k % 2 else esc(part))
    return "".join(out)


def H(text, size, top, t, ctx) -> str:
    acc = t.get("acc") or ("#066B76" if ctx["theme"] in LIGHT else GOLD)
    return (f'<h2 style="position:relative;margin:{top}px 0 0;font-family:Jost;font-weight:300;font-size:{size}px;line-height:1.02;'
            f'letter-spacing:-.015em"><style>.acc{{color:{acc}}}</style>{hook(text)}</h2>')


def tag(s, t) -> str:
    """The honesty label ('Demo shop · sample data', 'Concept build') as an outlined pill under the title."""
    return (f'<div style="position:relative;align-self:flex-start;margin-top:22px;{L.mono(t["lab"], 18)};letter-spacing:.12em;'
            f'border:1px solid {t["rule"]};padding:9px 16px;border-radius:30px">{esc(s["badge"])}</div>') if s.get("badge") else ""


def sub(text, t, top=26, size=38, width=880) -> str:
    return (f'<div style="position:relative;margin-top:{top}px;width:{width}px;font-size:{size}px;line-height:1.35;color:{t["sub"]}">'
            f'{esc(text)}</div>') if text else ""


# ---- layouts ---------------------------------------------------------------------------------------
def screen_cover(s, ctx, t) -> str:
    W, H_ = ctx["W"], ctx["H"]
    browser_dev = s.get("device") == "browser"
    w = s.get("device_width", 860 if browser_dev else 520)
    dev = device(dict(s, badge=None), ctx, ctx.get("art_url"), w, s.get("device_height", 620) if browser_dev else None)
    bleed = s.get("bleed", 220)
    return (top(s, ctx, t) + H(s["headline"], s.get("headline_size", 104), 56, t, ctx) + sub(s.get("sub"), t) + tag(s, t)
            + f'<div style="position:relative;flex:1;min-height:0"><div style="position:absolute;left:50%;transform:translateX(-50%) rotate({s.get("tilt", 0)}deg);'
              f'top:{s.get("device_top", 56)}px;margin-bottom:-{bleed}px">{dev}</div></div>'
            + f'<div style="position:relative;margin:0 -88px -80px;padding:26px 88px 80px;background:linear-gradient(to top,{t["bg"]} 55%,transparent)">'
            + f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="{L.mono(t["fg"], 22)}">{esc(s.get("swipe", "Swipe →"))}</div></div>'
            + rail(ctx, t) + '</div>')


def annotate(s, ctx, t) -> str:
    pins = s.get("pins", [])
    browser_dev = s.get("device") == "browser"
    marks = "".join(
        f'<div style="position:absolute;left:{p["x"]}%;top:{p["y"]}%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;'
        f'background:{t.get("gold", GOLD)};color:{t.get("on_gold", "#121515")};font-family:Outfit;font-weight:400;font-size:24px;display:flex;align-items:center;justify-content:center;'
        f'box-shadow:0 0 0 8px rgba(245,193,58,.28);z-index:2">{k + 1}</div>' for k, p in enumerate(pins))
    notes = "".join(
        f'<div style="position:relative;display:flex;gap:20px;align-items:flex-start;padding:18px 0;{"border-top:1px solid " + t["rule"] if k else ""}">'
        f'<div style="flex:none;width:40px;height:40px;border-radius:50%;border:2px solid {t["num"]};color:{t["num"]};font-size:21px;'
        f'display:flex;align-items:center;justify-content:center">{k + 1}</div>'
        f'<div style="font-size:{s.get("note_size", 32)}px;line-height:1.3">{esc(p["text"])}</div></div>' for k, p in enumerate(pins))
    if browser_dev:
        dev = device(s, ctx, ctx.get("art_url"), 904, s.get("device_height", 560), marks)
        body = f'<div style="position:relative;margin-top:36px">{dev}</div><div style="position:relative;margin-top:18px">{notes}</div>'
    else:
        dev = device(s, ctx, ctx.get("art_url"), s.get("device_width", 400), None, marks)
        body = (f'<div style="position:relative;flex:1;display:flex;gap:44px;align-items:center;margin-top:30px">{dev}'
                f'<div style="position:relative;flex:1">{notes}</div></div>')
    return (top(s, ctx, t) + H(s["title"], s.get("title_size", 72), 40, t, ctx) + body
            + ('<div style="flex:1"></div>' if browser_dev else "") + rail(ctx, t))


def _side(d, ctx, t, url, hot) -> str:
    light = ctx["theme"] in LIGHT
    border = "3px solid " + t.get("gold", GOLD) if hot else f"1px solid {t['rule']}"
    lab_col = (t.get("on_gold", "#121515") if hot else t["lab"])
    lab_bg = t.get("gold", GOLD) if hot else "transparent"
    inner = (f'<div style="position:relative;flex:1;border-radius:14px;overflow:hidden;background:#fff;min-height:0">{_img(url, d.get("focus", "50% 0%"))}</div>'
             if url else
             f'<div style="position:relative;flex:1;font-size:{d.get("size", 36)}px;line-height:1.3;{"opacity:.62;" if not hot else ""}">{esc(d.get("text", ""))}</div>')
    return (f'<div style="position:relative;flex:1;display:flex;flex-direction:column;gap:22px;padding:28px;border-radius:24px;'
            f'background:{_panel(ctx)};border:{border};box-shadow:{_shadow(ctx, .5) if hot else "none"};{"" if light or hot else ""}">'
            f'<div style="align-self:flex-start;{L.mono(lab_col, 20)};background:{lab_bg};padding:8px 14px;border-radius:20px;'
            f'{"border:1px solid " + t["rule"] if not hot else ""}">{esc(d.get("label", ""))}</div>{inner}</div>')


def split(s, ctx, t) -> str:
    urls = ctx.get("art_urls", {})
    l, r = s["left"], s["right"]
    return (top(s, ctx, t) + H(s["title"], s.get("title_size", 76), 40, t, ctx) + sub(s.get("lead"), t, 20, 34) + tag(s, t)
            + f'<div style="position:relative;flex:1;display:flex;gap:24px;margin-top:40px;min-height:0">'
            + _side(l, ctx, t, urls.get(l.get("asset")), False) + _side(r, ctx, t, urls.get(r.get("asset")), True) + '</div>'
            + rail(ctx, t))


def flow(s, ctx, t) -> str:
    urls = ctx.get("art_urls", {})
    ids = s["screens"]
    n = len(ids)
    marks = s.get("marks") or [f"{k + 1:02d}" for k in range(n)]      # e.g. ["A", "B"] for a this-or-that slide
    mark_size = 44 if s.get("marks") else 20
    w = s.get("phone_width", {2: 300, 3: 268, 4: 200}[n])
    cols = "".join(
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px">{phone(urls.get(a), w, ctx)}'
        f'<div style="width:{w + 20}px;text-align:center;font-size:{s.get("step_size", 26 if n > 3 else 30)}px;line-height:1.25">'
        f'<span style="{L.mono(t["num"], mark_size)};display:block;margin-bottom:6px">{esc(marks[k])}</span>{esc(st)}</div></div>'
        for k, (a, st) in enumerate(zip(ids, s.get("steps", [""] * n))))
    just = "space-between" if n > 2 else "space-evenly"
    return (top(s, ctx, t) + H(s["title"], s.get("title_size", 80), 40, t, ctx) + sub(s.get("lead"), t, 18, 34) + tag(s, t)
            + f'<div style="position:relative;flex:1;display:flex;justify-content:{just};align-items:center;margin-top:20px">{cols}</div>'
            + (H(s["ask"], 84, 20, t, ctx) + sub(s.get("ask_sub"), t, 14, 38)
               + ('<div style="height:48px"></div>' if ctx["n"] == 1 else "") if s.get("ask") else "") + rail(ctx, t))


def browser_layout(s, ctx, t) -> str:
    dev = browser(ctx.get("art_url"), 904, s.get("device_height", 700), ctx, s.get("url", ""),
                  (s.get("artwork") or {}).get("focus", "50% 0%"), s.get("badge"))
    return (top(s, ctx, t) + H(s["title"], s.get("title_size", 76), 40, t, ctx) + sub(s.get("lead"), t, 20, 34)
            + f'<div style="position:relative;flex:1;display:flex;align-items:center;justify-content:center;margin-top:24px">{dev}</div>'
            + rail(ctx, t))


def bignum(s, ctx, t) -> str:
    col = s.get("color") or t.get("acc") or ("#066B76" if ctx["theme"] in LIGHT else GOLD)
    return (top(s, ctx, t) + '<div style="flex:1"></div>'
            + f'<div style="position:relative;font-family:Jost;font-weight:300;font-size:{s.get("number_size", 340)}px;line-height:.9;'
              f'letter-spacing:-.04em;color:{col}">{esc(s["number"])}</div>'
            + H(s["caption"], s.get("caption_size", 64), 34, t, ctx)
            + (f'<div style="position:relative;margin-top:26px;{L.mono(t["dim"], 20)}">{esc(s["source"])}</div>' if s.get("source") else "")
            + '<div style="flex:1.2"></div>' + rail(ctx, t))


def versus(s, ctx, t) -> str:
    def card(d, tag):
        return (f'<div style="position:relative;flex:1;display:flex;flex-direction:column;gap:20px;padding:36px 32px;border-radius:26px;'
                f'background:{_panel(ctx)};box-shadow:{_shadow(ctx, .4)}"><div style="font-family:Jost;font-weight:300;font-size:120px;'
                f'line-height:1;color:{t["num"]}">{tag}</div><div style="font-size:44px;line-height:1.15">{esc(d["label"])}</div>'
                f'<div style="font-size:30px;line-height:1.35;color:{t["sub"]}">{esc(d.get("text", ""))}</div></div>')
    return (top(s, ctx, t) + H(s["title"], s.get("title_size", 88), 56, t, ctx)
            + f'<div style="position:relative;flex:1;display:flex;gap:26px;margin-top:52px;align-items:stretch;max-height:640px">'
            + card(s["left"], "A") + card(s["right"], "B") + '</div>'
            + sub(s.get("prompt", "Comment A or B."), t, 34, 34) + '<div style="flex:1"></div>' + rail(ctx, t))


def quote(s, ctx, t) -> str:
    return (top(s, ctx, t) + '<div style="flex:1"></div>'
            + f'<div style="position:relative;font-family:Jost;font-weight:300;font-size:200px;line-height:.6;color:{t["num"]}">“</div>'
            + H(s["quote"], s.get("quote_size", 92), 10, t, ctx)
            + (f'<div style="position:relative;margin-top:36px;{L.mono(t["lab"], 22)}">— {esc(s["by"])}</div>' if s.get("by") else "")
            + '<div style="flex:1.3"></div>' + rail(ctx, t))


# ---- studio versions of the base layouts ---------------------------------------------------------
def s_cover(s, ctx, t) -> str:
    return (top(s, ctx, t) + '<div style="flex:1"></div>' + H(s["headline"], s.get("headline_size", 128), 0, t, ctx)
            + sub(s.get("sub"), t, 34, 40) + '<div style="flex:1.1"></div>'
            + f'<div style="position:relative;{L.mono(t["fg"], 22)}">{esc(s.get("footer", "Swipe →"))}</div>' + rail(ctx, t))


def s_content(s, ctx, t) -> str:
    return (top(s, ctx, t) + '<div style="flex:1"></div>' + H(s["title"], s.get("title_size", 104), 0, t, ctx)
            + sub(s["lead"], t, 40, 42) + '<div style="flex:1.3"></div>' + rail(ctx, t))


def s_close(s, ctx, t) -> str:
    btn = (f'<div style="position:relative;align-self:flex-start;margin-top:56px;background:{t.get("gold", GOLD)};color:{t.get("on_gold", "#121515")};font-size:38px;'
           f'padding:28px 54px;border-radius:60px">{esc(s.get("cta", "Message us to begin"))}</div>')
    return (top(s, ctx, t) + '<div style="flex:1"></div>' + H(s["headline"], s.get("headline_size", 104), 0, t, ctx)
            + sub(s.get("sub"), t, 30, 40) + btn + '<div style="flex:1.2"></div>'
            + f'<div style="position:relative;{L.mono(t["lab"], 20)}">Above the ordinary.</div>' + rail(ctx, t))


def s_stat(s, ctx, t) -> str:
    return bignum({"number": s["stat"], "caption": s["caption"], "source": s.get("source"), "label": s.get("label")}, ctx, t)


# ---- grid-variety tiles (Dec 21): an image-led tile and a type-led tile ----------------------------
def photo(s, ctx, t) -> str:
    """Full-bleed image (a real photo, or a real site screen shown edge to edge) with little or no text.
    The label and wordmark sit on a soft scrim at the bottom so a site's own nav bar at the top stays clean."""
    a = s.get("artwork") or {}
    img = f'<div style="position:absolute;inset:0">{_img(ctx.get("art_url"), a.get("focus", "50% 0%"), a.get("fit", "cover"))}</div>'
    head = s.get("headline")
    reach = 52 if head else 30
    light = s.get("scrim_color") == "light" and not head          # light photos/sites: a mist scrim and the ink wordmark
    rgb = "244,249,249" if light else "8,12,12"
    k = s.get("scrim", .94 if light else .9)
    scrim = (f'<div style="position:absolute;inset:0;background:linear-gradient(to top,rgba({rgb},{k}) 0%,rgba({rgb},{k * .8}) 9%,'
             f'rgba({rgb},0) {reach}%)"></div>')
    logo = ctx["logo_url"] if light else (ctx.get("logo_light") or ctx["logo_url"])
    words = ""
    if head:
        words = (f'<div style="position:relative;color:#FFFFFF;margin-bottom:34px">' + H(head, s.get("headline_size", 96), 0, t, dict(ctx, theme="black"))
                 + (f'<div style="position:relative;margin-top:22px;width:880px;font-size:34px;line-height:1.35;color:#E3EAEA">'
                    f'{esc(s["sub"])}</div>' if s.get("sub") else "") + '</div>')
    pill = (f'<div style="{L.mono("#F4F9F9", 18)};letter-spacing:.12em;background:rgba(12,32,39,.82);padding:10px 16px;'
            f'border-radius:30px">{esc(s["badge"])}</div>') if s.get("badge") else "<div></div>"
    bar = (f'<div style="position:relative;display:flex;align-items:center;justify-content:space-between">{pill}'
           f'<img src="{logo}" style="height:40px;display:block;filter:drop-shadow(0 2px 8px rgba(0,0,0,.5))"></div>')
    return img + scrim + '<div style="flex:1"></div>' + words + bar


def poster(s, ctx, t) -> str:
    """Type as the image: 2-6 huge words filling the tile. For grid rhythm between screen and photo tiles."""
    kicker = (f'<div style="position:relative;{L.mono(t["lab"], 24)}">{esc(s["kicker"])}</div>') if s.get("kicker") else ""
    return (top(dict(s, label=s.get("label", "")), ctx, t) + '<div style="flex:1"></div>' + kicker
            + H(s["headline"], s.get("headline_size", 176), 24 if kicker else 0, t, ctx)
            + sub(s.get("sub"), t, 40, 40) + (H(s["ask"], 92, 70, t, ctx) + sub(s.get("ask_sub"), t, 20, 40) if s.get("ask") else "")
            + '<div style="flex:1.2"></div>'
            + (f'<div style="position:relative;{L.mono(t["fg"], 22)}">{esc(s["footer"])}</div>' if s.get("footer") else "")
            + rail(ctx, t))


LAYOUTS = {"screen-cover": screen_cover, "annotate": annotate, "split": split, "flow": flow, "browser": browser_layout,
           "bignum": bignum, "versus": versus, "quote": quote,
           "photo": photo, "poster": poster}
STUDIO_BASE = {"cover": s_cover, "content": s_content, "close": s_close, "single": s_cover, "stat": s_stat}
REQUIRED = {"screen-cover": ("headline",), "annotate": ("title",), "split": ("title",), "flow": ("title",), "browser": ("title",),
            "bignum": ("number", "caption"), "versus": ("title",), "quote": ("quote",),
            "photo": (), "poster": ("headline",)}
NEEDS_ART = ("screen-cover", "annotate", "browser", "photo")
