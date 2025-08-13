import re
import sys

project_slug = "{{ cookiecutter.project_slug }}"

# Solo se permiten letras, números, guiones y guiones bajos
if not re.match(r'^[a-zA-Z0-9_-]+$', project_slug):
    print(f"\n❌ Error: El nombre del proyecto '{project_slug}' contiene caracteres inválidos.")
    print("➡️  Solo se permiten letras, números, guiones (-) y guiones bajos (_).")
    sys.exit(1)  # Detiene la generación del proyecto
