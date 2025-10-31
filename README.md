# Proyecto Flask - Login básico

Este proyecto inicia una base en Flask con autenticación simple usando Flask-Login y formularios con Flask-WTF.

Usuario demo:
- Email: `user@example.com`
- Password: `secret123`

## Requisitos
- Python 3.10+

## Instalación
1. (Opcional) Crear y activar un entorno virtual.
2. Instalar dependencias:
```
pip install -r requirements.txt
```

## Ejecutar
```
set FLASK_APP=run.py
python run.py
```
Luego abre http://127.0.0.1:5000

Si tu navegador fuerza HTTPS, prueba http://localhost:5000 o cambia de puerto:
```
$env:FLASK_PORT="5050"
python .\run.py
```

## Pruebas
```
python -m unittest tests/smoke_test.py
```

## Migraciones (Flask-Migrate)
Primera vez:
```
set FLASK_APP=run.py
flask db init
flask db migrate -m "initial"
flask db upgrade
```
Desarrollos posteriores (cuando cambie el modelo):
```
flask db migrate -m "<mensaje>"
flask db upgrade
```
Semilla de datos demo (opcional):
```
flask seed --demo
```

## Próximos pasos
El proyecto ahora incluye:
- Persistencia con SQLite (Flask-SQLAlchemy) en `app.db` por defecto.
- Registro de usuarios (`/auth/register`), login (`/auth/login`) y logout (`/auth/logout`).
- Ruta protegida `/dashboard` con `@login_required`.

Variables de entorno (opcional via `.env`):
- `SECRET_KEY` (clave secreta de Flask)
- `DATABASE_URL` (por ejemplo `sqlite:///app.db`)
- `SESSION_COOKIE_SECURE` (1 para HTTPS en producción)
- `FLASK_USE_HTTPS`, `FLASK_HOST`, `FLASK_PORT`
- `CONFIRM_TOKEN_MAX_AGE`, `RESET_TOKEN_MAX_AGE`

Pruebas completas:
```
python -m unittest tests/auth_flow_test.py -v
```

Siguientes mejoras recomendadas:
- Restablecimiento de contraseña
- Confirmación de email
- Paginación y perfiles de usuario
 - Manejadores de errores 404/500 (ya incluidos con plantillas simples)
 - Opción “Recordarme” en login (ya incluida)

## Guía para colaborar (compartir proyecto)
1) Clonar o descargar la carpeta `TESIS`.
2) Crear entorno e instalar:
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
3) Migrar base y (opcional) semilla demo:
```
set FLASK_APP=run.py
flask db upgrade
flask seed --demo
```
4) Ejecutar:
```
python .\run.py
```
Credenciales demo: `user@example.com` / `secret123`

Archivos a no compartir públicamente:
- `.env` (usa `.env.example` como base)
- `app.db` (cada colaborador puede generarla con migraciones)
