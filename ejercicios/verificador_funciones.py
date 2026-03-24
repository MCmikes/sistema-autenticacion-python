
def verificar_credenciales(usuario, contrasena):
    if usuario == 'admin' and contrasena == '1234seguro':
        return True
    else:
        return False

# Este es se hace solo una línea posiblemente lo veras  profesionalmente

# def verificar_credenciales(usuario, contrasena):
#    return usuario == 'admin' and contrasena == '1234seguro'

def iniciar_sesion():
    
    MAXIMO_INTENTOS = 3
    contador = 0

    print('===== Bienvenidos a Compañia S.A =========\n')

    while True:
        # pedir usuario
        nombre_usuario = input('Ingresa tu Usuario: ')
        acceder = input('Ingresa tu contraseña: ')

        if verificar_credenciales(nombre_usuario, acceder):
            print(f'Acceso permitido. Bienvenido {nombre_usuario}\n')
            break
        else:
        
            contador += 1
            if contador == MAXIMO_INTENTOS:
                print('Sistema bloqueado. Has superado el límite de intentos')
                break
            else:
                print(f'Contraseña incorrecta. Te quedan {MAXIMO_INTENTOS - contador} intentos\n')

    
iniciar_sesion()











            