import datetime, threading, functools, http.server, socketserver, os, sys, time
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = "/workspace/work/medi-geo-shot-20261213"
os.makedirs(OUT, exist_ok=True)
ts = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

handler = functools.partial(Quiet, directory=ROOT)
httpd = socketserver.TCPServer(("127.0.0.1", 8765), handler)
httpd.allow_reuse_address = True
t = threading.Thread(target=httpd.serve_forever, daemon=True)
t.start()
time.sleep(0.6)

def shot(pg, name, full=False):
    p = os.path.join(OUT, f"{name}-{ts}.png")
    pg.screenshot(path=p, full_page=full)
    print("saved", p)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pg.goto("http://127.0.0.1:8765/", wait_until="networkidle")
    pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
    time.sleep(0.6)
    shot(pg, "desktop-hero")
    el = pg.query_selector("#process"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(pg, "desktop-process")
    el = pg.query_selector("#pricing"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(pg, "desktop-pricing")
    # report width of cards
    print("cards:", pg.eval_on_selector_all(".price-card", "els=>els.map(e=>Math.round(e.getBoundingClientRect().width))"))
    el = pg.query_selector("#contact"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(pg, "desktop-contact")
    # FAQ opened state
    el = pg.query_selector("#faq"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(pg, "desktop-faq")

    m = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    m.goto("http://127.0.0.1:8765/", wait_until="networkidle")
    m.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
    time.sleep(0.6)
    shot(m, "mobile-hero")
    el = m.query_selector("#pricing"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(m, "mobile-pricing")
    m.evaluate("document.querySelector('#pricing').scrollIntoView({block:'start'})")
    time.sleep(0.3)
    # capture whole pricing section on mobile
    sect = m.query_selector("#pricing")
    p = os.path.join(OUT, f"mobile-pricing-full-{ts}.png")
    sect.screenshot(path=p); print("saved", p)
    el = m.query_selector("#contact"); el.scroll_into_view_if_needed(); time.sleep(0.4)
    shot(m, "mobile-contact")
    b.close()

httpd.shutdown()
print("done")
