# Vault CLI 🔐

Gestor de contraseñas cifrado por línea de comandos, desarrollado en Python y ejecutado en Termux (Android).

## Características
- Cifrado fuerte con Fernet (AES)
- Contraseña maestra
- Almacenamiento local seguro
- Interfaz CLI simple
- Compatible con Linux / Termux

## Uso

Agregar credencial:
```bash
python main.py add --service gmail --user usuario --password clave
