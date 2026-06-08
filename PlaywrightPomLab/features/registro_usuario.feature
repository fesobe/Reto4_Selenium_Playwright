# language: es
Característica: Registro de usuario en Demoblaze

  Escenario: Registro exitoso de un nuevo usuario
    Dado que el usuario navega a la pagina de Demoblaze "https://www.demoblaze.com/"
    Cuando el usuario hace clic en el boton "Sign up" del menu superior
    Y completa el campo de usuario con "PruebasXYZ_10"
    Y completa el campo de contraseña con "Password123"
    Y hace clic en el boton "Sign up" del formulario
    Entonces el sistema debe mostrar una alerta flotante con el texto "Sign up successful."