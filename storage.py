import json
from crypto import encrypt, decrypt

VAULT_FILE = "vault.dat"

def save_vault(data: dict, master_password: str):
    raw = json.dumps(data).encode()
    encrypted = encrypt(raw, master_password)
    with open(VAULT_FILE, "wb") as f:
        f.write(encrypted)

def load_vault(master_password: str) -> dict:
    try:
        with open(VAULT_FILE, "rb") as f:
            encrypted = f.read()
        decrypted = decrypt(encrypted, master_password)
        return json.loads(decrypted.decode())
    except FileNotFoundError:
        return {}
    except Exception:
        print("❌ Contraseña maestra incorrecta")
        exit(1)
