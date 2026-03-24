import json
from datetime import datetime

def cargar_archivo():
    with open('usuarios.json', 'r', encoding='utf-8') as archivo:
        datos = json.load(archivo)
        return datos

def registrar_intento(usuario, exitoso):
    
    with open('log_accesos.txt', 'a', encoding='utf-8') as f:
        f.write(f'{datetime.now().strftime("[ %Y-%m-%d %H:%M:%S ]")} {exitoso} - usuario: {usuario} \n')  

def verificar_credenciales(usuario, contrasena):
   
   for credenciales in cargar_archivo():
       if credenciales["usuario"] == usuario and credenciales["contrasena"] == contrasena:
           return True
   return False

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
            exito = 'EXITOSO'
            registrar_intento(nombre_usuario, exito)
            break
        else:        
            contador += 1
            exito = 'FALLIDO'
            registrar_intento(nombre_usuario, exito)
            if contador == MAXIMO_INTENTOS:
                print('Sistema bloqueado. Has superado el límite de intentos')
                break
            else:
                
                print(f'Contraseña incorrecta. Te quedan {MAXIMO_INTENTOS - contador} intentos\n')
                
                
if __name__ == "__main__":
    iniciar_sesion()
