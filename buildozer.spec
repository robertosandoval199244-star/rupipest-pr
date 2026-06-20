[app]

# Nombre visible de la app
title = Rupipest Movil

# Nombre del paquete Android
package.name = rupipestmovil
package.domain = org.rupipest

# Carpeta del proyecto
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,db,txt,md,json
source.exclude_dirs = .venv,venv,bin,.buildozer,__pycache__,.git,.github

# Archivo principal
entrypoint = main.py

# Version
version = 0.1.0

# Dependencias Python para Android
requirements = python3,kivy

# Icono de la app
icon.filename = assets/icon.png

# Pantalla vertical
orientation = portrait
fullscreen = 0

# Permisos. CAMERA queda listo para evidencias fotograficas futuras.
android.permissions = CAMERA

# Arquitectura: arm64-v8a es la mas estable para Android moderno y evita errores de doble compilacion.
android.archs = arm64-v8a

# Configuracion Android
android.api = 35
android.minapi = 23
android.ndk = 25b
android.accept_sdk_license = True
android.skip_update = False

# Bootstrap de Kivy
p4a.bootstrap = sdl2

# Carpeta de salida
bin_dir = ./bin

[buildozer]
log_level = 2
warn_on_root = 0
