
usuario_correcto = 'admin'
contra_correcta = '1234seguro'

print('===== Bienvenidos a Compañia S.A =========\n')

# pedir usuario 
nombre_usuario = input('Ingresa tu Usuario: ')
acceder = input('Ingresa tu contraseña: ')


if usuario_correcto == nombre_usuario and contra_correcta == acceder:
    print(f'Acceso permitido, Bienvenido {nombre_usuario}')
else:
    print('Acceso denegado, usuario o contraseña incorrectos...')












