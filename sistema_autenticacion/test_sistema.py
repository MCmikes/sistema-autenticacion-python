from sistema_logs import verificar_credenciales

def test_acceso_exitoso():
    assert verificar_credenciales('admin', '1234seguro') == True

def test_contrasena_incorrecta():
    assert verificar_credenciales('admin', 'wrongpass') == False

def test_usuario_inexistente():
    assert verificar_credenciales('', 'wrongpass') == False

def test_contrasena_vacia():
    assert verificar_credenciales('admin', '') == False

def test_usuario_con_espacios():
    assert verificar_credenciales(' admin ', '') == False

def test_contrasena_con_espacios():
    assert verificar_credenciales('admin', ' 1234seguro ') == False

def test_usuario_mayusculas():
    assert verificar_credenciales('ADMIN', '1234seguro') == False

def test_usuario_numero():
    assert verificar_credenciales(1234, '1234seguro') == False

def test_contrasena_numero():
    assert verificar_credenciales('admin', '1234') == False

def test_ambos_vacios():
    assert verificar_credenciales('', '') == False