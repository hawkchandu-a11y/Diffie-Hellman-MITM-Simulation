
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def run_module(module):
    print("\n" + "=" * 50)
    print(f"RUNNING: {module}")
    print("=" * 50 + "\n")

    subprocess.run(
        [sys.executable, str(BASE_DIR / module)],
        cwd=BASE_DIR
    )

def dashboard():
    while True:
        print("\n" + "=" * 50)
        print("       DIFFIE-HELLMAN MITM SECURITY LAB")
        print("=" * 50)

        print("1. Diffie-Hellman Key Exchange")
        print("2. AES-256 Encryption Demo")
        print("3. MITM Attack Simulation")
        print("4. MITM Prevention Test")
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ")

        modules = {
            "1": "key_exchange.py",
            "2": "encryption.py",
            "3": "mitm_attack.py",
            "4": "secure_exchange.py"
        }

        if choice in modules:
            run_module(modules[choice])
            input("\nPress Enter to return to dashboard...")

        elif choice == "5":
            print("\nExiting Security Lab. Goodbye!")
            break

        else:
            print("\nInvalid choice. Try again.")

if __name__ == "__main__":
    dashboard()
