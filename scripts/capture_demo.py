"""Browser smoke test and real application previews; uses only synthetic memories."""
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

PORT = 8531
URL = f"http://127.0.0.1:{PORT}"


def capture(browser, scheme: str) -> None:
    page = browser.new_page(
        viewport={"width": 1440, "height": 1380},
        device_scale_factor=1,
        color_scheme=scheme,
    )
    page.goto(URL)
    page.get_by_role("button", name="Load demo memories").wait_for(timeout=30000)
    page.get_by_role("button", name="Load demo memories").click()
    page.get_by_text("8", exact=True).first.wait_for(timeout=20000)
    page.get_by_role("textbox", name="Search memories").fill("inspection")
    page.get_by_role("button", name="Retrieve memories").click()
    page.get_by_text("01 / Supplier inspection plan", exact=True).wait_for(timeout=20000)
    page.screenshot(path=f"assets/dashboard-{scheme}.png", full_page=True)
    page.set_viewport_size({"width": 430, "height": 932})
    page.wait_for_timeout(700)
    page.screenshot(path=f"assets/mobile-{scheme}.png", full_page=True)
    page.get_by_role("textbox", name="Search memories").scroll_into_view_if_needed()
    page.screenshot(path=f"assets/mobile-recall-{scheme}.png", full_page=True)
    page.get_by_text("01 / Supplier inspection plan", exact=True).scroll_into_view_if_needed()
    page.screenshot(path=f"assets/mobile-results-{scheme}.png", full_page=True)
    page.close()


def main() -> None:
    Path("assets").mkdir(exist_ok=True)
    server = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", str(PORT),
         "--server.address", "127.0.0.1"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(60):
            try:
                with urllib.request.urlopen(f"{URL}/_stcore/health", timeout=1):
                    break
            except OSError:
                time.sleep(0.5)
        else:
            raise RuntimeError("Streamlit health check timed out.")
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
            for scheme in ("light", "dark"):
                capture(browser, scheme)
            browser.close()
    finally:
        server.terminate()
        server.wait(timeout=10)


if __name__ == "__main__":
    main()
