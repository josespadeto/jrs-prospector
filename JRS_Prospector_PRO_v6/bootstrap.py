from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

# main.py usa str.removeprefix(), que só existe a partir do Python 3.9.
MIN_PYTHON = (3, 9)

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
REQ = ROOT / "requirements.txt"
LAUNCHER = ROOT / "abrir.py"
LOG = ROOT / "jrs_bootstrap.log"
MARKER = VENV / ".jrs_requirements_ok"


def log(msg: str) -> None:
    try:
        print(msg, flush=True)
    except UnicodeEncodeError:
        # Console que não codifica algum caractere (ex.: pasta com acento em code page antiga).
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        try:
            print(msg.encode(encoding, errors="replace").decode(encoding), flush=True)
        except Exception:
            pass
    except Exception:
        pass
    try:
        with LOG.open("a", encoding="utf-8") as f:
            f.write(msg + "\n")
    except Exception:
        pass


def venv_python() -> Path:
    if os.name == "nt":
        return VENV / "Scripts" / "python.exe"
    return VENV / "bin" / "python"


def run(cmd: list[str], label: str) -> None:
    log(f"[JRS] {label}")
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        raise RuntimeError(f"{label} falhou (código {result.returncode}).")


def check_python_version() -> None:
    if sys.version_info < MIN_PYTHON:
        raise RuntimeError(
            f"Python {sys.version.split()[0]} é antigo demais. O JRS Prospector precisa de "
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} ou mais novo. Instale uma versão atual "
            "em python.org e tente novamente."
        )


def requirements_signature() -> str:
    if not REQ.is_file():
        raise FileNotFoundError(f"Arquivo de dependências não encontrado: {REQ}")
    data = REQ.read_bytes()
    return hashlib.sha256(data).hexdigest()


def remove_venv() -> None:
    shutil.rmtree(VENV, ignore_errors=True)
    if VENV.exists():
        raise RuntimeError(
            f"Não foi possível remover o ambiente virtual antigo em: {VENV}. "
            "Feche o JRS e qualquer programa que o esteja usando e apague a pasta .venv manualmente."
        )


def venv_is_healthy(py: Path) -> bool:
    """O Python do venv executa e o pip está disponível?"""
    try:
        result = subprocess.run(
            [str(py), "-m", "pip", "--version"],
            cwd=ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=90,
        )
        return result.returncode == 0
    except Exception:
        return False


def create_venv() -> None:
    log("[1/3] Criando ambiente virtual...")
    builder = venv.EnvBuilder(with_pip=True, clear=False, symlinks=False)
    try:
        builder.create(VENV)
    except Exception as exc:
        # Não deixa para trás um venv pela metade (com python, mas sem pip).
        shutil.rmtree(VENV, ignore_errors=True)
        if os.name != "nt":
            raise RuntimeError(
                "Não foi possível criar o ambiente Python. Em Debian/Ubuntu, instale "
                "python3-venv e python3-pip e tente novamente."
            ) from exc
        raise


def ensure_venv() -> Path:
    py = venv_python()

    if VENV.exists() and not py.exists():
        log("[JRS] Ambiente virtual incompleto detectado. Recriando...")
        remove_venv()

    if py.exists() and not venv_is_healthy(py):
        log("[JRS] Ambiente virtual com defeito (Python ou pip não executa). Recriando...")
        remove_venv()

    if not py.exists():
        create_venv()
        if not py.exists():
            raise RuntimeError(f"O Python do ambiente virtual não foi criado em: {py}")
        if not venv_is_healthy(py):
            raise RuntimeError(
                "O ambiente virtual foi criado, mas o pip não funciona nele. "
                "Em Debian/Ubuntu, instale python3-venv e python3-pip e tente novamente."
            )
    else:
        log("[1/3] Ambiente virtual encontrado.")

    return py


def ensure_dependencies(py: Path) -> None:
    signature = requirements_signature()
    installed_signature = ""
    if MARKER.exists():
        try:
            installed_signature = MARKER.read_text(encoding="utf-8").strip()
        except Exception:
            pass

    if installed_signature == signature:
        log("[2/3] Dependências já verificadas.")
        return

    run([str(py), "-m", "pip", "install", "--disable-pip-version-check", "-r", str(REQ)], "[2/3] Instalando/verificando dependências...")
    try:
        MARKER.write_text(signature, encoding="utf-8")
    except OSError as exc:
        log(f"[AVISO] Dependências instaladas, mas não foi possível gravar o marcador: {exc}")


def launch(py: Path) -> int:
    if not LAUNCHER.is_file():
        raise FileNotFoundError(f"Arquivo do aplicativo não encontrado: {LAUNCHER}")
    log("[3/3] Iniciando JRS Prospector...")
    # executar abrir.py com o Python do venv; lista de argumentos evita problemas
    # de quoting em caminhos com espaço/acento.
    proc = subprocess.Popen([str(py), str(LAUNCHER)], cwd=ROOT)
    try:
        return proc.wait()
    except KeyboardInterrupt:
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
        except Exception as exc:
            log(f"[AVISO] Não foi possível confirmar o encerramento: {exc}")
        return 130


def main() -> int:
    try:
        LOG.write_text("", encoding="utf-8")
    except Exception:
        pass

    log("============================================")
    log("JRS Prospector v5.4 - Seleção direta e Dossiê Integrado")
    log("============================================")
    log(f"[JRS] Python base: {sys.executable}")
    log(f"[JRS] Versão: {sys.version.split()[0]}")
    log(f"[JRS] Pasta: {ROOT}")
    log("")

    try:
        check_python_version()
        py = ensure_venv()
        ensure_dependencies(py)
        return launch(py)
    except Exception as exc:
        log("")
        log(f"[ERRO] {type(exc).__name__}: {exc}")
        log(f"[ERRO] Consulte também: {LOG}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
