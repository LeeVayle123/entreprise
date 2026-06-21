import os
import sys
import importlib.util

# Résout le conflit entre le fichier app.py et le dossier app/
# en chargeant dynamiquement le package app/ dans sys.modules
current_dir = os.path.dirname(os.path.abspath(__file__))
pkg_dir = os.path.join(current_dir, "app")
init_file = os.path.join(pkg_dir, "__init__.py")

if os.path.exists(init_file):
    spec = importlib.util.spec_from_file_location("app", init_file)
    real_app = importlib.util.module_from_spec(spec)
    sys.modules["app"] = real_app
    spec.loader.exec_module(real_app)
    
    # Expose create_app et l'instance app pour gunicorn et run.py
    create_app = real_app.create_app
    app = create_app()
else:
    raise ImportError("Le dossier 'app' ou son fichier '__init__.py' est introuvable.")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
