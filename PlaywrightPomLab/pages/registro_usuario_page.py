"""
Page Object para el proceso de Registro (Sign Up) en https://demoblaze.com.
"""
import allure
from .base_page import BasePage

class RegistroUsuarioPage(BasePage):
    """
    Representa el flujo de registro de usuarios en Demoblaze.
    """

    # ── Selectores ──────────────────────────────────────────────────────────
    # Botón Sign up del menú superior
    SIGNUP_MENU_BUTTON = "#signin2"
    
    # Campos y botones del formulario de registro
    USERNAME_INPUT = "#sign-username"
    PASSWORD_INPUT = "#sign-password"
    SUBMIT_BUTTON = "button[onclick='register()']"

    # URL Base
    DEMOBLAZE_URL = "https://demoblaze.com"

    def __init__(self, page):
        super().__init__(page)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def abrir_demoblaze(self):
        """Navega directamente a la página principal de Demoblaze."""
        with allure.step(f"Navegar a la página de Demoblaze: {self.DEMOBLAZE_URL}"):
            self.navigate_to(self.DEMOBLAZE_URL)
            # CAMBIO: Usar "load" en lugar de "networkidle" para evitar bloqueos de red
            self.page.wait_for_load_state("load")
            self.take_screenshot("Página principal de Demoblaze")

    def click_signup(self):
        """Hace clic en la opción 'Sign up'. """
        with allure.step("Hacer clic en el botón 'Sign up'. "):
            self.wait_for_selector(self.SIGNUP_MENU_BUTTON)
            self.page.locator(self.SIGNUP_MENU_BUTTON).click()
            # Esperamos a que el input del modal sea visible para asegurar que abrió
            self.wait_for_selector(self.USERNAME_INPUT)
            self.take_screenshot("Modal de Registro Abierto")

    def llenar_formulario_registro(self, usuario_blaze: str, contrasenia: str):
        """Completa los campos de usuario_blaze y contraseña."""
        with allure.step("Completar formulario con usuario_blaze"):
            self.page.locator(self.USERNAME_INPUT).fill(usuario_blaze)
            self.page.locator(self.PASSWORD_INPUT).fill(contrasenia)
            self.take_screenshot("Formulario de registro completado")

    def submit_signup_and_get_alert(self) -> str:
        """
        Hace clic en el botón de registro del formulario y captura el mensaje 
        de la alerta nativa del navegador (dialog).
        """
        alert_text = []

        with allure.step("Hacer clic en el botón 'Sign up' del formulario"):
            # Creamos el listener para capturar la alerta nativa de JavaScript

            def handle_dialog(dialog):
                alert_text.append(dialog.message)
                dialog.accept()

            # Registramos el evento antes del clic
            self.page.on("dialog", handle_dialog)
            
            # Hacemos clic en el botón de registro
            self.page.locator(self.SUBMIT_BUTTON).click()
            
            # Espera breve para que el navegador procese el diálogo e inserte el texto en la lista
            self.page.wait_for_timeout(1500)
            
            # Quitamos el listener para no interferir en futuras alertas
            self.page.remove_listener("dialog", handle_dialog)

            # Adjuntamos el resultado obtenido al reporte de Allure como texto
            resultado_alerta = alert_text[0] if alert_text else "No se detectó alerta"
            allure.attach(
                resultado_alerta,
                name="Mensaje de Alerta Capturado",
                attachment_type=allure.attachment_type.TEXT
            )
            
            return resultado_alerta
