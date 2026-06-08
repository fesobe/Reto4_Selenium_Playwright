"""
Page Object para el proceso de Inicio de Sesión (Log In) en https://demoblaze.com.
"""
import allure
from .base_page import BasePage

class LoginUsuarioPage(BasePage):
    """
    Representa el flujo de inicio de sesión de usuarios en Demoblaze.
    """

    # ── Selectores ──────────────────────────────────────────────────────────
    # Botón Log in
    LOGIN_MENU_BUTTON = "#login2"
    
    # Campos y botones del formulario de inicio de sesión
    USERNAME_INPUT = "#loginusername"
    PASSWORD_INPUT = "#loginpassword"
    SUBMIT_BUTTON = "button[onclick='logIn()']"
    
    # Elemento que confirma el login exitoso en el menú superior
    NAME_USER_DISPLAY = "#nameofuser"

    # URL Base
    DEMOBLAZE_URL = "https://demoblaze.com"

    def __init__(self, page):
        super().__init__(page)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def abrir_demoblaze(self):
        """Navega directamente a la página principal de Demoblaze."""
        with allure.step(f"Navegar a la página de Demoblaze: {self.DEMOBLAZE_URL}"):
            self.navigate_to(self.DEMOBLAZE_URL)
            self.page.wait_for_load_state("load")
            self.take_screenshot("Página principal de Demoblaze")

    def click_login_menu(self):
        """Hace clic en la opción 'Log in' """
        with allure.step("Hacer clic en el botón 'Log in' del menú"):
            self.wait_for_selector(self.LOGIN_MENU_BUTTON)
            self.page.locator(self.LOGIN_MENU_BUTTON).click()
            # Esperamos a que el input del modal sea visible para asegurar que abrió
            self.wait_for_selector(self.USERNAME_INPUT)
            self.take_screenshot("Modal de Login Abierto")

    def llenar_formulario_login(self, usuario_blaze: str, contrasenia: str):
        """Completa los campos de usuario y contraseña"""
        with allure.step("Completar formulario de inicio de sesión"):
            self.page.locator(self.USERNAME_INPUT).fill(usuario_blaze)
            self.page.locator(self.PASSWORD_INPUT).fill(contrasenia)
            self.take_screenshot("Formulario de login completado")

    def submit_login(self):
        """Hace clic en el botón de Log in del formulario."""
        with allure.step("Hacer clic en el botón 'Log in' del formulario"):
            self.page.locator(self.SUBMIT_BUTTON).click()
            # Espera breve para procesamiento de la autenticación
            self.page.wait_for_timeout(1500)

    def obtener_texto_bienvenida(self) -> str:
        """Obtiene el texto de bienvenida superior ('Welcome <usuario>') despues del Login."""
        with allure.step("Verificar el texto de bienvenida en el menú superior"):
            self.wait_for_selector(self.NAME_USER_DISPLAY)
            texto_bienvenida = self.page.locator(self.NAME_USER_DISPLAY).text_content()
            self.take_screenshot("Validación de ingreso exitoso")
            return texto_bienvenida.strip() if texto_bienvenida else ""