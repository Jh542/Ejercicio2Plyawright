import os
from playwright.sync_api import expect
from src.config.driver_config import iniciar_navegador, cerrar_navegador
from src.pages.login_page import LoginPage


def test_login_saucedemo():
    playwright, browser, context, page = iniciar_navegador()
    login_page = LoginPage(page)

    base_url = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    usuario = os.getenv("TEST_USERNAME", "standard_user")
    password = os.getenv("TEST_PASSWORD", "secret_sauce")

    try:
        page.goto(base_url)
        assert "Swag Labs" in page.title()

        login_page.login(usuario, password)
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(page.locator("[data-test='title']")).to_have_text("Products")
    finally:
        cerrar_navegador(playwright, browser, context)