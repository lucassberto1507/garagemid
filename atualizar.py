import pathlib
import subprocess
import sys

BASE_DIR = pathlib.Path(__file__).resolve().parent
TARGET_HTML = BASE_DIR / "index.html"
STAGING_TXT = BASE_DIR / "index.txt"
PUBLICAR_PY = BASE_DIR / "publicar.py"


def main():
    if STAGING_TXT.exists():
        html = STAGING_TXT.read_text(encoding="utf-8").strip()
        if not html:
            print("O arquivo index.txt esta vazio.")
            sys.exit(1)
        TARGET_HTML.write_text(html + "\n", encoding="utf-8")
        print(f"Atualizado: {TARGET_HTML.name} (a partir de {STAGING_TXT.name})")
    elif not TARGET_HTML.exists():
        print("Crie o arquivo index.txt com o codigo HTML antes de rodar.")
        sys.exit(1)
    else:
        print(f"Nenhum index.txt encontrado. Publicando estado atual de {TARGET_HTML.name}...")

    if PUBLICAR_PY.exists():
        subprocess.run([sys.executable, str(PUBLICAR_PY)], check=True)
    else:
        print("Aviso: publicar.py nao encontrado na pasta.")


if __name__ == "__main__":
    main()
