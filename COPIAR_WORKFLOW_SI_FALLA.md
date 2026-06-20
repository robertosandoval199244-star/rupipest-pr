# Copiar workflow si GitHub no detecta Actions

Crea este archivo en GitHub:

```text
.github/workflows/build-apk.yml
```

Contenido:

```yaml
name: Crear APK de Android

on:
  workflow_dispatch:
  push:
    branches:
      - main
      - principal
      - master

permissions:
  contents: read

jobs:
  build-android:
    name: Generar APK Rupipest
    runs-on: ubuntu-latest
    timeout-minutes: 120

    steps:
      - name: Descargar codigo
        uses: actions/checkout@v4

      - name: Compilar con Buildozer
        uses: ArtemSBulgakov/buildozer-action@v1
        id: buildozer
        with:
          command: buildozer -v android debug
          workdir: .
          buildozer_version: stable

      - name: Mostrar APK generada
        run: |
          echo "Archivo generado por Buildozer: ${{ steps.buildozer.outputs.filename }}"
          ls -lah bin || true

      - name: Subir APK
        uses: actions/upload-artifact@v4
        with:
          name: APK-Rupipest
          path: ${{ steps.buildozer.outputs.filename }}
          if-no-files-found: error
```
