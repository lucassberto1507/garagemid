import pathlib
import subprocess
import sys

BASE_DIR = pathlib.Path(__file__).resolve().parent
TARGET_HTML = BASE_DIR / "index.html"
STAGING_TXT = BASE_DIR / "index.txt"
PUBLICAR_PY = BASE_DIR / "publicar.py"


def main():
    has_html = TARGET_HTML.exists()
    has_txt = STAGING_TXT.exists()

    if has_html and has_txt:
        html_mtime = TARGET_HTML.stat().st_mtime
        txt_mtime = STAGING_TXT.stat().st_mtime
        if txt_mtime > html_mtime:
            txt_content = STAGING_TXT.read_text(encoding="utf-8").strip()
            if not txt_content:
                print("O arquivo index.txt esta vazio.")
                sys.exit(1)
            TARGET_HTML.write_text(txt_content + "\n", encoding="utf-8")
            print(f"Atualizado: {TARGET_HTML.name} (a partir de {STAGING_TXT.name} mais recente)")
        else:
            print(f"Mantendo {TARGET_HTML.name} (mais recente que {STAGING_TXT.name}).")
    elif has_txt and not has_html:
        txt_content = STAGING_TXT.read_text(encoding="utf-8").strip()
        if not txt_content:
            print("O arquivo index.txt esta vazio.")
            sys.exit(1)
        TARGET_HTML.write_text(txt_content + "\n", encoding="utf-8")
        print(f"Criado: {TARGET_HTML.name} (a partir de {STAGING_TXT.name})")
    elif has_html:
        print(f"Usando {TARGET_HTML.name} atual...")
    else:
        print("Nenhum index.html ou index.txt encontrado na pasta.")
        sys.exit(1)

    if PUBLICAR_PY.exists():
        subprocess.run([sys.executable, str(PUBLICAR_PY)], check=True)
    else:
        print("Aviso: publicar.py nao encontrado na pasta.")


if __name__ == "__main__":
    main()