"""Add apps that appear on the App Store or Google Play to apps.manual.json without anyone editing it.

Used by tools/sync_store_data.py. For every store app the manual file does not know yet:
  - the same app on the other store is found by package name (com.orientpro.vizmath = com.orientpro.VizMath)
    or by brand name (the shortest part of the store name: "Lock Screen Notes - Pinbord" -> Pinbord);
  - an app already in the manual file just gains the missing store id;
  - a new app gets an entry with a slug, name, brand, tagline, category and accent colours from its icon,
    its icon in assets/icons/<slug>.png, and generatePage, so it gets its own landing page.
Hand edits to an auto-added entry are kept: entries are only ever added or given a missing store id.
"""
import colorsys, io, json, os, re, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def split_name(name):
    """'VizMath: 3D Math Visualizer' -> ('VizMath', '3D Math Visualizer'); a name with no separator is its own brand."""
    parts = [p.strip() for p in re.split(r"\s*[:|]\s*|\s+[-–—]\s+", name) if p.strip()]
    if len(parts) < 2:
        return name.strip(), None
    brand = min(parts, key=lambda p: (len(p.split()), parts.index(p)))
    return brand, " ".join(p for p in parts if p != brand) or None


def play_details(package):
    """Name, category and icon of a public Play listing (from its schema.org block)."""
    page = fetch(f"https://play.google.com/store/apps/details?id={package}&hl=en&gl=US").decode("utf-8", "ignore")
    m = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S)
    d = json.loads(m.group(1)) if m else {}
    cat = (d.get("applicationCategory") or "").replace("_AND_", " & ").replace("_", " ").title()
    return {"name": d.get("name") or package, "category": cat or None, "icon": d.get("image")}


# ---- colours ---------------------------------------------------------------------------------------------
PAPER, PAPER_DARK = (0xFB, 0xF8, 0xF3), (0x1B, 0x18, 0x14)


def _lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(x / 255) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _hex(c):
    return "#%02X%02X%02X" % tuple(int(round(x)) for x in c)


def _shift(c, toward_light, bg, target=4.5):
    """Change lightness until the colour reads on bg at WCAG AA."""
    h, l, s = colorsys.rgb_to_hls(*(x / 255 for x in c))
    for _ in range(100):
        rgb = tuple(x * 255 for x in colorsys.hls_to_rgb(h, l, s))
        if _contrast(rgb, bg) >= target:
            return rgb
        l = min(1, l + 0.01) if toward_light else max(0, l - 0.01)
    return rgb


def accents(icon_png):
    """Accent colours from the icon: its most common clearly coloured shade."""
    from PIL import Image
    im = Image.open(io.BytesIO(icon_png)).convert("RGB").resize((48, 48)).quantize(8).convert("RGB")
    colours = [c for _, c in sorted(im.getcolors(), reverse=True)]
    vivid = [c for c in colours if colorsys.rgb_to_hls(*(x / 255 for x in c))[2] > 0.3 and 0.15 < colorsys.rgb_to_hls(*(x / 255 for x in c))[1] < 0.85]
    base = (vivid or colours)[0]
    on = (255, 255, 255) if _contrast(base, (255, 255, 255)) >= _contrast(base, PAPER_DARK) else PAPER_DARK
    return {"accent": _hex(base), "accentInk": _hex(_shift(base, False, PAPER)),
            "accentInkDark": _hex(_shift(base, True, PAPER_DARK)), "accentOn": _hex(on)}


def save_icon(root, slug, url):
    from PIL import Image
    raw = fetch(url)
    path = os.path.join(root, "assets", "icons", f"{slug}.png")
    if not os.path.exists(path):
        Image.open(io.BytesIO(raw)).convert("RGB").resize((256, 256), Image.LANCZOS).save(path, optimize=True)
    return raw


# ---- matching and adding -----------------------------------------------------------------------------------
def unique_slug(brand, taken, package=None):
    # a short brand makes the slug (Pinbord -> pinbord); a long store name with no brand in it uses the
    # package's last part instead (Car Dashboard Auto Car Widgets, com.orlproducts.cardashboard -> cardashboard)
    source = brand if len(brand.split()) <= 2 or not package else package.rsplit(".", 1)[-1]
    base = re.sub(r"[^a-z0-9]+", "-", source.lower()).strip("-") or "app"
    slug, n = base, 2
    # only another app in apps.manual.json blocks a slug; a hand-written puffly.html is this app's own page
    while slug in taken:
        slug, n = f"{base}-{n}", n + 1
    return slug


def existing_pages(root, slug):
    """Pages that already exist on the site for this slug: hand-written at the repo root, Astro pages, or
    a privacy page built from site/src/data/privacy/<slug>.json."""
    def page(name):
        if os.path.exists(os.path.join(root, f"{name}.html")) or \
                os.path.exists(os.path.join(root, "site", "src", "pages", f"{name}.astro")):
            return f"/{name}.html"
        return None
    web = {"landing": page(slug), "privacy": page(f"{slug}-privacy"), "terms": page(f"{slug}-terms"),
           "support": page(f"{slug}-support")}
    if not web["privacy"] and os.path.exists(os.path.join(root, "site", "src", "data", "privacy", f"{slug}.json")):
        web["privacy"] = f"/{slug}-privacy.html"
    return web


def link_pages(root, m):
    """Fill an auto-added app's missing page links from what exists now. A hand-written landing page wins
    over the generated one, so the two never fight over /<slug>.html. Returns True if anything changed."""
    found, changed = existing_pages(root, m["slug"]), False
    for k, v in found.items():
        if v and not m["web"].get(k):
            m["web"][k] = v
            changed = True
    if m["web"].get("landing") and m.get("generatePage"):
        m["generatePage"] = False
        changed = True
    return changed


def run(root, manual, store, play):
    """Mutates manual["apps"]; returns a list of human-readable changes."""
    apps = manual["apps"]
    changes = []
    by_ios = {m["appStoreId"]: m for m in apps if m.get("appStoreId")}
    by_play = {m["playPackage"].lower(): m for m in apps if m.get("playPackage")}

    def find_entry(bundle=None, brand=None):
        for m in apps:
            a = store.get(m.get("appStoreId"))
            if bundle and ((a and a["bundleId"].lower() == bundle.lower()) or (m.get("playPackage") or "").lower() == bundle.lower()):
                return m
        for m in apps:
            names = [m.get("brand"), m.get("name"), split_name(store[m["appStoreId"]]["trackName"])[0] if m.get("appStoreId") in store else None]
            if brand and norm(brand) in {norm(n) for n in names if n}:
                return m
        return None

    # 1. App Store apps the manual file does not know
    for tid, a in sorted(store.items()):
        if tid in by_ios:
            continue
        brand, tagline = split_name(a["trackName"])
        m = find_entry(a["bundleId"], brand)
        if m and not m.get("appStoreId"):
            m["appStoreId"] = tid
            m.pop("iosStatus", None)
            changes.append(f'{m["slug"]}: now on the App Store ({a["trackName"]})')
            by_ios[tid] = m
            continue
        slug = unique_slug(brand, {x["slug"] for x in apps}, a["bundleId"])
        entry = {"slug": slug, "appStoreId": tid, "playPackage": None,
                 "web": existing_pages(root, slug),
                 "priority": False, "group": "current", "generatePage": True, "brand": brand, "tagline": tagline,
                 "autoAdded": True}
        try:
            entry.update(accents(save_icon(root, slug, a["artworkUrl512"])))
        except Exception as e:
            print(f"WARNING {slug}: no icon or colours ({e})")
        entry["generatePage"] = not entry["web"]["landing"]   # a hand-written page is the landing page
        apps.append(entry)
        by_ios[tid] = entry
        changes.append(f'{slug}: new App Store app "{a["trackName"]}"')

    # 2. Google Play apps the manual file does not know
    for pkg in play or []:
        if pkg.lower() in by_play:
            continue
        try:
            d = play_details(pkg)
        except Exception as e:
            print(f"WARNING {pkg}: could not read the Play listing ({e})")
            continue
        brand, tagline = split_name(d["name"])
        m = find_entry(pkg, brand)
        if m and not m.get("playPackage"):
            m["playPackage"] = pkg
            m.pop("androidStatus", None)
            changes.append(f'{m["slug"]}: now on Google Play ({pkg})')
            by_play[pkg.lower()] = m
            continue
        slug = unique_slug(brand, {x["slug"] for x in apps}, pkg)
        entry = {"slug": slug, "appStoreId": None, "playPackage": pkg,
                 "web": existing_pages(root, slug),
                 "priority": False, "group": "current", "iosStatus": None, "name": d["name"], "category": d["category"],
                 "generatePage": True, "brand": brand, "tagline": tagline, "autoAdded": True}
        try:
            entry.update(accents(save_icon(root, slug, d["icon"] + "=s512")))
        except Exception as e:
            print(f"WARNING {slug}: no icon or colours ({e})")
        entry["generatePage"] = not entry["web"]["landing"]   # a hand-written page is the landing page
        apps.append(entry)
        by_play[pkg.lower()] = entry
        changes.append(f'{slug}: new Google Play app "{d["name"]}"')

    # auto-added apps pick up pages written since (privacy, support, a hand-written landing page)
    for m in apps:
        if m.get("autoAdded") and link_pages(root, m):
            changes.append(f'{m["slug"]}: linked to its pages on the site ({", ".join(k for k, v in m["web"].items() if v)})')

    # entries without colours fall back to the ORIENTPRO brand colours
    b = manual.get("brand", {})
    for m in apps:
        for k in ("accent", "accentInk", "accentInkDark", "accentOn"):
            m.setdefault(k, b.get(k))
    return changes
