"""
Step definitions para el  feature: Inicio de sesión de usuario en Demoblaze.
Usa pytest-bdd para mapear los pasos Gherkin a código Python.
Incluye decoradores Allure para enriquecer el reporte.
"""
import allure
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from pages.login_usuario_page import LoginUsuarioPage

# ── Cargar todos los escenarios del archivo .feature ─────────────────────────
scenarios("../features/login_usuario.feature")

# ── Given ───────────────────────────────────────────────────────────────────
@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@given('que el usuario navega a la pagina de Demoblaze "https://www.demoblaze.com/"')
def navegar_demoblaze(login_usuario_page: LoginUsuarioPage):
    """Navega a la URL base de Demoblaze."""
    with allure.step("Abrir la página principal de Demoblaze"):
        login_usuario_page.abrir_demoblaze()

# ── When ────────────────────────────────────────────────────────────────────
@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@when('el usuario hace clic en el boton "Log in" del menu superior')
def click_login_menu(login_usuario_page: LoginUsuarioPage):
    """Abre el formulario de inicio de sesión."""
    with allure.step("Hacer clic en el botón 'Log in' del menú"):
        login_usuario_page.click_login_menu()

@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@when(parsers.parse('completa el campo de usuario de login con "{usuario_login}"'))
def completar_usuario(login_usuario_page: LoginUsuarioPage, usuario_login: str):
    """Escribe el nombre de usuario en el formulario de login."""
    with allure.step("Ingresar el nombre de usuario Blaze"):
        login_usuario_page.page.locator(login_usuario_page.USERNAME_INPUT).fill(usuario_login)
        login_usuario_page.take_screenshot("Formulario de login diligenciado")

@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@when(parsers.parse('completa el campo de contraseña de login con "{contrasenia}"'))
def completar_password(login_usuario_page: LoginUsuarioPage, contrasenia: str):
    """Escribe la contraseña en el formulario de login."""
    with allure.step("Ingresar contraseña en el formulario"):
        login_usuario_page.page.locator(login_password_page := login_usuario_page.PASSWORD_INPUT).fill(contrasenia)
        login_usuario_page.take_screenshot("Formulario de login diligenciado")

@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@when('hace clic en el boton "Log in" del formulario')
def submit_login_form(login_usuario_page: LoginUsuarioPage):
    """Envía el formulario de inicio de sesión."""
    with allure.step("Presionar el botón de Log in del formulario"):
        login_usuario_page.submit_login()

# ── Then ────────────────────────────────────────────────────────────────────
@allure.feature("Inicio de Sesión")
@allure.story("Inicio de sesión exitoso con credenciales válidas")
@allure.severity(allure.severity_level.NORMAL)
@then(parsers.parse('el sistema debe permitir el ingreso y mostrar el usuario "{texto_esperado}" en el menu'))
def verify_welcome_text(login_usuario_page: LoginUsuarioPage, texto_esperado: str):
    """Verifica que el elemento de bienvenida refleje el usuario correcto en la interfaz."""
    with allure.step(f"Validar que el texto de bienvenida sea: '{texto_esperado}'"):
        mensaje_actual = login_usuario_page.obtener_texto_bienvenida()
        
        assert mensaje_actual == texto_esperado, (
            f"ERROR de validación: Se esperaba el texto de bienvenida '{texto_esperado}', "
            f"pero la interfaz muestra: '{mensaje_actual}'"
        )