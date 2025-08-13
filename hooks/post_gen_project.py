import os
import shutil
import subprocess

print("✅ ¡Proyecto creado exitosamente!")

if shutil.which("git"):
    try:
        subprocess.run(["git", "init"], check=True)
        print("📂 Repositorio Git inicializado correctamente.")
    except subprocess.CalledProcessError:
        print("❌ Error al inicializar el repositorio Git.")
else:
    print("⚠️ Git no está instalado. Saltando inicialización.")
