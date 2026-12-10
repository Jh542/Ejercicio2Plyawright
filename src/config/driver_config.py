import os
import time
from playwright.sync_api import sync_playwright


def iniciar_navegador():
    headless = os.getenv("HEADLESS", "false").strip().lower() == "true"

    args = []
    if headless:
        args.extend([
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
        ])

    playwright = sync_playwright().start()

    timeout_ms = int(os.getenv("PLAYWRIGHT_TIMEOUT", "20000"))
    slow_mo_ms = 0 if headless else int(os.getenv("SLOW_MO", "400"))

    browser = playwright.chromium.launch(
        headless=headless,
        slow_mo=slow_mo_ms,
        args=args,
    )

    context = browser.new_context(
        viewport={"width": 1920, "height": 1080} if headless else None
    )
    context.set_default_timeout(timeout_ms)
    page = context.new_page()

    return playwright, browser, context, page


def cerrar_navegador(playwright, browser, context=None):
    headless = os.getenv("HEADLESS", "false").strip().lower() == "true"
    espera_cierre_seg = float(os.getenv("CIERRE_ESPERA_SEG", "3"))

    if not headless and espera_cierre_seg > 0:
        time.sleep(espera_cierre_seg)

    if context is not None:
        context.close()
    if browser is not None:
        browser.close()
    if playwright is not None:
        playwright.stop()