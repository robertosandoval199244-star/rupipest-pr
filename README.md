# Rupipest Móvil - Base APK corregida

Proyecto base en **Python + Kivy** para crear una APK Android de control de plagas.

## Usuario inicial

```text
Usuario: admin
Contraseña: 1234
```

## Correcciones incluidas

- Workflow de GitHub Actions sin `yes | buildozer`, para evitar `Broken pipe`.
- Compilación con `ArtemSBulgakov/buildozer-action@v1`, que usa imagen Docker preparada para Buildozer.
- `buildozer.spec` con `android.accept_sdk_license = True`.
- Compilación solo para `arm64-v8a` para reducir fallas en python-for-android.
- Artifact final llamado `APK-Rupipest`.
- `log_level = 2` para que los errores salgan completos si algo falla.

## Cómo generar la APK

1. Sube estos archivos a un repositorio de GitHub.
2. Entra a **Actions / Comportamiento**.
3. Abre **Crear APK de Android**.
4. Presiona **Run workflow / Ejecutar flujo de trabajo**.
5. Cuando salga verde, descarga el artifact **APK-Rupipest**.
6. Descomprime el ZIP descargado; dentro estará el archivo `.apk`.

## Importante

Desactiva la traducción automática de Chrome en GitHub. La traducción puede mostrar nombres como `empleos`, `corre`, `con`, pero el YAML real debe mantenerse en inglés técnico.
