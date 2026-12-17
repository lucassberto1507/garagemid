import datetime
import subprocess


def run(cmd):
    print(f"> {cmd}")
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != 0:
        print("Erro:", res.stderr.strip())
        raise SystemExit(1)


def main():
    msg = input("Resumo da alteracao (ou Enter para data/hora): ").strip()
    if not msg:
        msg = f"Atualizacao GaragemID - {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}"

    run("git add .")
    run(f'git commit -m "{msg}"')
    run("git push -u origin main")
    print("\nPronto! Alteracoes enviadas para o GitHub.")


if __name__ == "__main__":
    main()
