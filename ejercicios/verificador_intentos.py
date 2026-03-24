MAXIMO_INTENTOS = 3
usuario_correcto = 'admin'
contra_correcta = '1234seguro'
contador = 0

print('===== Bienvenidos a Compañia S.A =========\n')

while True:
    # pedir usuario
    nombre_usuario = input('Ingresa tu Usuario: ')
    acceder = input('Ingresa tu contraseña: ')

    if usuario_correcto == nombre_usuario and contra_correcta == acceder:
        print(f'Acceso permitido. Bienvenido {nombre_usuario}\n')
        break
    else:
        
        contador += 1
        print(f'Contraseña incorrecta. Te quedan {MAXIMO_INTENTOS - contador} intentos\n')
        if contador == MAXIMO_INTENTOS:
            print('Sistema bloqueado. Has superado el límite de intentos')
            break
            
   
           
            
            






