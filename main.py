import argparse
import getpass
from storage import save_vault, load_vault

parser = argparse.ArgumentParser(description="Vault CLI - Password Manager")
parser.add_argument("action", choices=["add", "get", "list"])
parser.add_argument("--service", help="Nombre del servicio")
parser.add_argument("--user", help="Usuario")
parser.add_argument("--password", help="Contraseña")

args = parser.parse_args()

master_password = getpass.getpass("Master password: ")
vault = load_vault(master_password)

if args.action == "add":
    if not args.service or not args.user or not args.password:
        print("Faltan argumentos")
        exit(1)

    vault[args.service] = {
        "user": args.user,
        "password": args.password
    }
    save_vault(vault, master_password)
    print("✔ Credencial guardada")

elif args.action == "get":
    if not args.service:
        print("Debes indicar --service")
        exit(1)

    print(vault.get(args.service, "No existe"))

elif args.action == "list":
    if not vault:
        print("Bóveda vacía")
    else:
        for service in vault:
            print("-", service)
