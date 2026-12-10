from playwright.sync_api import Page


class LoginPage:
    # Selectores
    CAMPO_USUARIO = "#user-name"
    CAMPO_CONTRASENA = "[name='password']"
    BOTON_LOGIN = "[data-test='login-button']"

    def __init__(self, page: Page):
        self.page = page

    # Acciones
    def ingresar_usuario(self, usuario: str):
        self.page.locator(self.CAMPO_USUARIO).fill(usuario)

    def ingresar_pass(self, password: str):
        self.page.locator(self.CAMPO_CONTRASENA).fill(password)

    def click_boton_login(self):
        self.page.locator(self.BOTON_LOGIN).click()

    # Acciones en conjunto
    def login(self, usuario: str, password: str):
        self.ingresar_usuario(usuario)
        self.ingresar_pass(password)
        self.click_boton_login()