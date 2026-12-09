# Actualización

1. Conservar el checkout anterior o un commit local. Leer CHANGELOG y el contrato de contenido.
2. Ejecutar las pruebas indicadas en README y revisar visualmente los cambios en el simulador.
3. Activar `.venv`, conectar por USB y consultar `mpremote connect list`.
4. Ejecutar con el puerto real:

```sh
./update.sh --port /dev/cu.usbmodemEJEMPLO --dry-run
./update.sh --port /dev/cu.usbmodemEJEMPLO
```

`update.sh` e `install.sh` usan deliberadamente el mismo despliegue idempotente en comportamiento: contenido idéntico produce la misma aplicación, aunque cada instalación conserva otro directorio de recuperación. No actualizan firmware. Una incompatibilidad de firmware se resuelve por separado y requiere autorización.

Se crea `backups/<fecha-hora>/main.py` y `deployment.json` en el Mac; el respaldo solo cubre el launcher porque las versiones anteriores de la aplicación permanecen en la Pico. Conservar ambos. Los respaldos están excluidos de Git.

Cada archivo subido se lee de vuelta y se compara byte a byte antes de seleccionar el nuevo arranque. Si falla una copia, no se cambia el launcher. Repetir el comando crea otro staging; el directorio incompleto no se ejecuta. Si falta espacio, detenerse, consultar `mpremote connect PUERTO fs ls` y retirar únicamente versiones obsoletas identificadas y respaldadas. Nunca eliminar la versión indicada en `main.py` ni la que se quiere usar para rollback.

Para volver a una versión anterior, seguir [recuperación](recovery.md). Tras actualizar, probar botones y un ciclo completo antes de desconectar el Mac.
