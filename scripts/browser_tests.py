#!/usr/bin/env python3
"""Run the web checker's browser tests (tests/index.html) in headless Chrome, no clicking.

    python3 scripts/browser_tests.py            # prints "33/33 passed", exit 0 when all pass
    python3 scripts/browser_tests.py --page     # also print the checker page's title and trust line (en + zh)

Serves the repo on a free local port, opens the tests in a throwaway Chrome profile
(nothing from your own browser is read or changed; the profile is deleted afterwards)
and reads the result line the tests write into the page.

Finds Chrome, Chromium, Edge or Brave in the usual places; set CHROME=/path/to/binary
to use another. Exit codes: 0 all passed, 1 a test failed, 2 no browser or no result.
"""

import argparse
import functools
import glob
import html
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

MAC_APPS = [
    "Google Chrome.app/Contents/MacOS/Google Chrome",
    "Chromium.app/Contents/MacOS/Chromium",
    "Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "Brave Browser.app/Contents/MacOS/Brave Browser",
]
ON_PATH = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser"]


def find_browser():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for base in ("/Applications", os.path.expanduser("~/Applications")):
        for app in MAC_APPS:
            p = os.path.join(base, app)
            if os.path.exists(p):
                return p
    for name in ON_PATH:
        p = shutil.which(name)
        if p:
            return p
    for p in glob.glob(r"C:\Program Files*\Google\Chrome\Application\chrome.exe"):
        return p
    return None


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # always test today's files
        super().end_headers()


def serve():
    handler = functools.partial(_Quiet, directory=ROOT)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def dump_dom(browser, url, lang="en-US", budget_ms=20000, timeout=120):
    profile = tempfile.mkdtemp(prefix="megaphone-chrome-")
    try:
        cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               "--disable-extensions", "--user-data-dir=" + profile, "--lang=" + lang,
               "--accept-lang=" + lang, "--virtual-time-budget=%d" % budget_ms, "--dump-dom", url]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.stdout
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def parse_results(dom):
    """Return (passed, total, [failure lines]) from the tests page, or None if it never finished."""
    m = re.search(r"<h1>(\d+)/(\d+) passed</h1>", dom)
    if not m:
        return None
    fails = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
             for x in re.findall(r'<div style="color:\s*crimson[^"]*">(.*?)</div>', dom, re.S)]
    return int(m.group(1)), int(m.group(2)), fails


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--page", action="store_true", help="also show the checker page's title and trust line")
    args = ap.parse_args()

    browser = find_browser()
    if not browser:
        print("No Chrome / Chromium / Edge / Brave found. Set CHROME=/path/to/browser.", file=sys.stderr)
        return 2
    httpd = serve()
    base = "http://127.0.0.1:%d" % httpd.server_address[1]
    try:
        res = None
        for attempt in range(2):  # a cold first start can miss the time budget
            res = parse_results(dump_dom(browser, "%s/tests/index.html?v=%d" % (base, time.time())))
            if res:
                break
        if not res:
            print("The tests page never showed a result (browser: %s)." % browser, file=sys.stderr)
            return 2
        passed, total, fails = res
        print("%d/%d passed" % (passed, total))
        for f in fails:
            print("  FAIL " + f)
        if args.page:
            for lang in ("en-US", "zh-CN"):
                dom = dump_dom(browser, base + "/docs/", lang=lang, budget_ms=8000)
                title = re.search(r"<title>(.*?)</title>", dom, re.S)
                trust = re.search(r'class="trust"[^>]*>(.*?)</a>', dom, re.S)
                print("%s  title: %s" % (lang, html.unescape(title.group(1)) if title else "?"))
                print("%s  trust: %s" % (lang, html.unescape(trust.group(1)) if trust else "?"))
        return 0 if passed == total else 1
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    sys.exit(main())
