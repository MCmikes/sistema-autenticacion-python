# Sistema de Autenticación con Python

Sistema de login con registro de usuarios, auditoría de accesos y pruebas automáticas. Construido como proyecto de aprendizaje de Python orientado a QA y ciberseguridad.

## Funcionalidades

- Login con límite de 3 intentos antes de bloqueo
- Registro de usuarios nuevos con validaciones
- Usuarios almacenados en archivo JSON externo
- Log de auditoría con fecha y hora de cada intento
- 10 pruebas automáticas con pytest

## Estructura del proyecto
```
curso_python/
├── sistema_autenticacion/
│   ├── sistema_logs.py
│   ├── registro_usuarios.py
│   ├── test_sistema.py
│   └── usuarios.json
├── ejercicios/
│   ├── calculadora_edad.py
│   ├── verificador_acceso.py
│   ├── verificador_intentos.py
│   ├── verificador_funciones.py
│   ├── sistema_multiusuario.py
│   └── sistema_archivos.py
└── README.md
```

## Tecnologías

- Python 3.12
- pytest
- JSON
- Linux Mint

## Cómo correr el proyecto

Clonar el repositorio:
```bash
git clone https://github.com/MCmikes/sistema-autenticacion-python
```

Correr el sistema de login:
```bash
python3 sistema_logs.py
```

Registrar un usuario nuevo:
```bash
python3 registro_usuarios.py
```

Correr las pruebas:
```bash
pytest test_sistema.py -v
```

## Autor

MCmikes — Estudiante de Ingeniería en Sistemas  
Guatemala 🇬🇹