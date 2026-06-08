"""
Step definitions para la feature: Registro usuario en Demoblaze.
Usa pytest-bdd para mapear los pasos Gherkin a código Python.
Incluye decoradores Allure para enriquecer el reporte.
"""
import uuid
import allure
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from pages.registro_usuario_page import RegistroUsuarioPage

# ── Cargar todos los escenarios del archivo .feature ─────────────────────────
scenarios("../features/registro_usuario.feature")

# Generamos un sufijo único para el caso de uso del "nombre único"
#USUARIO_ALEATORIO = f"user_auto_{uuid.uuid4().hex[:6]}"

# ── Given ───────────────────────────────────────────────────────────────────
@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@given('que el usuario navega a la pagina de Demoblaze "https://www.demoblaze.com/"')
def navegar_demoblaze(registro_usuario_page: RegistroUsuarioPage):
    """Navega a la URL base de Demoblaze."""
    with allure.step("Abrir la página principal de Demoblaze"):
        registro_usuario_page.abrir_demoblaze()

# ── When ────────────────────────────────────────────────────────────────────
@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@when('el usuario hace clic en el boton "Sign up" del menu superior')
def click_signup_menu(registro_usuario_page: RegistroUsuarioPage):
    """Abre el formlario de registro."""
    with allure.step("Hacer clic en el botón 'Sign up' del menú"):
        registro_usuario_page.click_signup()

@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@when(parsers.parse('completa el campo de usuario con "{usuario_blaze}"'))
def completar_usuario(registro_usuario_page: RegistroUsuarioPage, usuario_blaze: str):
    """Escribe un nombre de usuario dinámico y único en el formulario."""
    with allure.step("Ingresar el nombre de usuario Blaze"):
        registro_usuario_page.page.locator(registro_usuario_page.USERNAME_INPUT).fill(usuario_blaze)
        registro_usuario_page.take_screenshot("Formulario de registro diligenciado")


@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@when(parsers.parse('completa el campo de contraseña con "{contrasenia}"'))
def completar_password(registro_usuario_page: RegistroUsuarioPage, contrasenia: str):
    """Escribe la contraseña del .feature."""
    with allure.step("Ingresar contraseña en el formulario"):
        registro_usuario_page.page.locator(registro_usuario_page.PASSWORD_INPUT).fill(contrasenia)
        registro_usuario_page.take_screenshot("Formulario de registro diligenciado")

@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@when('hace clic en el boton "Sign up" del formulario')
def submit_signup_form(registro_usuario_page: RegistroUsuarioPage, pytestconfig):
    """Envía el formulario y almacena el mensaje de la alerta de forma temporal."""
    with allure.step("Presionar el botón de registro y capturar respuesta"):
        # Almacenamos el texto de la alerta temporalmente en la instancia de la página
        # para que pueda ser evaluado en el siguiente paso (Then)
        registro_usuario_page.captured_alert_text = registro_usuario_page.submit_signup_and_get_alert()

# ── Then ────────────────────────────────────────────────────────────────────
@allure.feature("Registro de Usuario")
@allure.story("Registro exitoso de un nuevo usuario")
@allure.severity(allure.severity_level.NORMAL)
@then(parsers.parse('el sistema debe mostrar una alerta flotante con el texto "{texto_esperado}"'))
def verify_alert_text(registro_usuario_page: RegistroUsuarioPage, texto_esperado: str):
    """Verifica que el mensaje capturado coincida con el esperado."""
    with allure.step(f"Validar que el mensaje sea: '{texto_esperado}'"):
        mensaje_actual = getattr(registro_usuario_page, "captured_alert_text", "No se capturó alerta")
        
        assert mensaje_actual == texto_esperado, (
            f"ERROR de validación: Se esperaba la alerta '{texto_esperado}', "
            f"pero el navegador arrojó: '{mensaje_actual}'"
        )