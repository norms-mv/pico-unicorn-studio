# Publicar con GitHub Desktop

## Primera publicación

1. Iniciar sesión en GitHub Desktop con la cuenta donde se publicará el proyecto.
2. Elegir **File → Add Local Repository…** y seleccionar la carpeta `pico-unicorn-studio` de este proyecto. Ya contiene Git: no crear otro repositorio dentro.
3. Revisar **Changes** y **History**. El trabajo preparado debe estar confirmado en `main`; no deben aparecer respaldos ni `secrets.py`.
4. Pulsar **Publish repository**. Nombre sugerido: `pico-unicorn-studio`. Descripción: `Christmas animations and a web simulator for Raspberry Pi Pico / Pico W + Pimoroni Pico Unicorn Pack.`
5. Desmarcar **Keep this code private** para hacerlo público y elegir la cuenta personal correcta.
6. Pulsar **Publish Repository**. Después usar **View on GitHub** y comprobar README, licencia MIT y visibilidad Public.
7. Revisar la pestaña Actions: el workflow ejecuta validación y pruebas. La publicación del repositorio no activa GitHub Pages.

Si ya existe un repositorio con ese nombre en la cuenta, elegir otro nombre o conectar el remoto existente después de comprobar que pertenece a este proyecto. No forzar un push sobre un repositorio con trabajo ajeno.

## Privacidad de commits

La preparación inicial usa una identidad genérica del proyecto con correo `contributors@example.invalid` para evitar publicar el correo personal del historial local original. No se atribuirá automáticamente a tu perfil de GitHub. Para próximos commits puedes configurar en GitHub Desktop tu correo **noreply** exacto, disponible en GitHub → Settings → Emails, y comprobar que la configuración del repositorio lo usa. El historial anterior se conserva solo en un bundle dentro de `backups/`, excluido de Git; no subir ese respaldo.

## Actualizaciones

Revisar Changes, escribir un resumen, hacer **Commit to main** y después **Push origin**. Ejecutar antes las pruebas de README. Nunca forzar la inclusión de archivos ignorados.

Fuente: [Añadir un repositorio local a GitHub con GitHub Desktop](https://docs.github.com/en/desktop/adding-and-cloning-repositories/adding-an-existing-project-to-github-using-github-desktop).
