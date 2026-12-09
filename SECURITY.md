# Seguridad y privacidad

La versión 0.1.0 reproduce contenido local; no conecta la Pico a Wi-Fi, no abre servicios de red en la Pico y no necesita credenciales. El simulador no envía datos a servicios externos. Servirlo con `--bind 127.0.0.1` limita el servidor de desarrollo al Mac.

Publicar código no publica por sí mismo el contenido del dispositivo. Solo deben subirse archivos versionados del proyecto, nunca la carpeta completa como ZIP sin revisar. `.gitignore` excluye respaldos, entornos virtuales, artefactos, firmware UF2, `secrets.py`, archivos `.env` y claves. No usar `git add -f` para forzar esos archivos.

Si una credencial llega a un commit público, borrarla en el siguiente commit no basta: revocarla o rotarla y limpiar el historial. Revisar también autor y correo de commits antes de publicar.

El JSON es contenido de confianza producido por el proyecto: validar antes de instalar. La comparación de lectura posterior detecta errores de transferencia, pero no autentica contenido de terceros. El instalador copia archivos y cambia el arranque; el firmware se instala por separado desde Pimoroni verificando SHA-256.

Para reportar una vulnerabilidad, usar el canal privado de GitHub Security Advisories si el propietario lo ha habilitado. No publicar credenciales, respaldos ni datos privados en issues. Esta versión no tiene auditoría de seguridad externa.
