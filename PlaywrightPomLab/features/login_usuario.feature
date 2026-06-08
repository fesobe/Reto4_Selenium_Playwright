# language: es
Característica: Inicio de sesión de usuario en Demoblaze

  Escenario: Inicio de sesión exitoso de un usuario registrado
    Dado que el usuario navega a la pagina de Demoblaze "https://www.demoblaze.com/"
    Cuando el usuario hace clic en el boton "Log in" del menu superior
    Y completa el campo de usuario de login con "PruebasXYZ_01"
    Y completa el campo de contraseña de login con "Password123"
    Y hace clic en el boton "Log in" del formulario
    Entonces el sistema debe permitir el ingreso y mostrar el usuario "Welcome PruebasXYZ_01" en el menu