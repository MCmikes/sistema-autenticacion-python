import sqlite3

conn = sqlite3.connect('usuario.db')
cursor = conn.cursor()

def crear_tabla():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios(
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            contrasena TEXT NOT NULL
        )
    ''')

def obtener_usuarios():
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios')
    filas = cursor.fetchall()
    return [dict(fila) for fila in filas]

def agregar_usuario(usuario, contrasena):
    datos = [(usuario, contrasena)]
    cursor.executemany('INSERT INTO usuarios (nombre, contrasena) VALUES (?,?)', datos)
    conn.commit()

def usuario_existe(usuario):
    cursor.execute('SELECT 1 FROM usuarios WHERE nombre = ?',(usuario,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not False


