import database


def guardar_usuario(usuario, contrasena):
    datos = database.agregar_usuario(usuario, contrasena)
    return datos
        
def crear_contra():
    while True:
        registrar_contra = input('Ingresar Contraseña: ')
        
        # Validar longitud
        if len(registrar_contra) < 8:
            print('Error: la contraseña debe tener mínimo 8 caracteres\n')
            continue
        
        # Validar espacios
        if " " in registrar_contra:
            print('Error: la contraseña no debe tener espacios. Intente nuevamente\n')
            continue
        
        # Confirmar contraseña
        confirmar = input('Confirmar Contraseña: ')
        
        if registrar_contra == confirmar:
            return registrar_contra
        else:
            print('Error: las contraseñas no coinciden. Intente nuevamente.\n')

def crear_usuario(usuario):

    while True:
        registrar_nombre = input('Crea un nombre de usuario: ')

        usuarios_existentes = [u["nombre"] for u in usuario]
          
        if registrar_nombre == "":
            print('Ingrese un nombre de usuario válido\n')
        elif " " in registrar_nombre:
            print('Error: el nombre de usuario no puede tener espacios\n')
        elif registrar_nombre in usuarios_existentes:
            print(f'Error: El usuario {registrar_nombre} ya exite elige otro\n')
        else:
            return registrar_nombre

def registrar_usuario():
    print('======== Bienvenido a Registrar Usuarios de Empresa S.A =========\n')
    usuarios = database.obtener_usuarios()


    while True:
        usuario = crear_usuario(usuarios)
        contrasena = crear_contra()
                
        guardar_usuario(usuario,contrasena)
        print(f"\n¡Registro exitoso!")
        print(f"Usuario: {usuario}")
        print(f"Contraseña: {'*' * len(contrasena)}")
        
        continuar = input('\n¿Registrar otro usuario? (s/n): ').lower()
        if continuar != 's':
            print('¡Gracias por usar el sistema!')
            break

# Ejecutar
registrar_usuario()