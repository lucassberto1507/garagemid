import datetime
import subprocess


def run(cmd, allow_fail=False):
    print(f"> {cmd}")
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != 0:
        err = res.stderr.strip() or res.stdout.strip()
        if allow_fail:
            return res.returncode, err
        print("Erro:", err)
        raise SystemExit(1)
    return 0, ""


def main():
    msg = input("Resumo da alteracao (ou Enter para data/hora): ").strip()
    if not msg:
        msg = f"Atualizacao GaragemID - {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}"

    run("git add .")
    _, status_out = run("git status --porcelain", allow_fail=True)
    if status_out.strip():
        run(f'git commit -m "{msg}"')
    else:
        print("Nenhuma alteracao nova para commitar.")

    run("git push -u origin main")
    print("\nPronto! Alteracoes enviadas para o GitHub.")


if __name__ == "__main__":
    main()