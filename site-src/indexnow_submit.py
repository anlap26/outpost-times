# -*- coding: utf-8 -*-
"""Submit outposttimes.com URLs to IndexNow (Bing, Yandex, Seznam, Naver...).

The key is `indexnow_key` in site-src/site.json; build.py writes docs/<key>.txt.

  python3 site-src/indexnow_submit.py            # pages changed since $INDEXNOW_BEFORE (CI), else all
  python3 site-src/indexnow_submit.py --all      # every URL in docs/sitemap.xml
  add --wait to wait until the live key file is served (after a Pages deploy)
  add --dry-run to print the list only
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "docs")
ENDPOINT = "https://api.indexnow.org/indexnow"


def config():
    cfg = json.load(open(os.path.join(HERE, "site.json"), encoding="utf-8"))
    key = str(cfg.get("indexnow_key") or "").strip().lower()
    if not re.fullmatch(r"[0-9a-f]{32}", key):
        raise SystemExit("site.json: indexnow_key must be 32 hex characters")
    base = cfg["base_url"].rstrip("/")
    return key, base


def sitemap_urls():
    with open(os.path.join(DOCS, "sitemap.xml"), encoding="utf-8") as f:
        return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", f.read())


def changed_urls(before, base, known):
    try:
        out = subprocess.run(["git", "diff", "--name-only", f"{before}..HEAD", "--", "docs/"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    urls = []
    for p in out:
        if not p.endswith("index.html"):
            continue
        rel = p[len("docs/"):-len("index.html")]
        u = f"{base}/{rel}"
        if u in known:
            urls.append(u)
    return urls


def wait_for_key(base, key, timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            with urllib.request.urlopen(f"{base}/{key}.txt", timeout=20) as r:
                if r.read().decode().strip() == key:
                    return True
        except Exception:
            pass
        time.sleep(20)
    return False


def submit(urls, base, key):
    host = urlparse(base).netloc
    for i in range(0, len(urls), 10000):
        body = json.dumps({"host": host, "key": key, "keyLocation": f"{base}/{key}.txt",
                           "urlList": urls[i:i + 10000]}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print("IndexNow", r.status, len(urls[i:i + 10000]), "URLs")
        except urllib.error.HTTPError as e:
            print("IndexNow HTTP", e.code, e.read()[:300])
            if e.code not in (200, 202):
                return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--wait", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    key, base = config()
    known = sitemap_urls()
    urls = None
    before = os.environ.get("INDEXNOW_BEFORE", "")
    if not a.all and before and not re.fullmatch(r"0+", before):
        urls = changed_urls(before, base, set(known))
    if urls is None:
        urls = known
    if not urls:
        print("Nothing to submit."); return 0
    print(len(urls), "URLs")
    if a.dry_run:
        print("\n".join(urls[:50])); return 0
    if a.wait and not wait_for_key(base, key):
        print("Key file not live yet; skipping."); return 0
    return 0 if submit(urls, base, key) else 1


if __name__ == "__main__":
    sys.exit(main())
