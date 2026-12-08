"""Sveglia la dashboard Streamlit se è in sospensione. Exit 1 se non si sveglia."""
import sys
from playwright.sync_api import sync_playwright

URL = "https://segmentazione-clientela-pw28.streamlit.app/"
MARKER = "Segmentazione automatica della clientela"  # titolo dell'app
WAKE_BUTTON = "Yes, get this app back up!"


def app_awake(page):
    # l'app gira in un iframe: cerca il titolo in tutti i frame
    for f in page.frames:
        try:
            if MARKER in f.inner_text("body", timeout=2000):
                return True
        except Exception:
            pass
    return False


def wait_awake(page, seconds):
    for _ in range(seconds // 5):
        if app_awake(page):
            return True
        page.wait_for_timeout(5000)
    return False


with sync_playwright() as p:
    page = p.chromium.launch().new_page()
    page.goto(URL, timeout=60000)
    if wait_awake(page, 60):
        print("App già sveglia.")
        sys.exit(0)
    btn = page.get_by_text(WAKE_BUTTON)
    if btn.count():
        print("App in sospensione: clicco il pulsante di risveglio.")
        btn.first.click()
    ok = wait_awake(page, 180)
    print("App sveglia." if ok else "ERRORE: l'app non risulta sveglia.")
    sys.exit(0 if ok else 1)
