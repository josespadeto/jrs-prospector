from __future__ import annotations

import os
import json
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVER_LOG = ROOT / "jrs_server.log"
APP_NAME = "JRS Prospector"
APP_VERSION = "5.4"


def existing_jrs(start: int = 8765, end: int = 8775) -> str | None:
    """Reutiliza apenas uma instância da mesma versão do Prospector."""
    for port in range(start, end + 1):
        url = f"http://127.0.0.1:{port}"
        try:
            with urllib.request.urlopen(url + "/api/status", timeout=0.3) as response:
                data = json.loads(response.read().decode("utf-8", errors="replace"))
                if data.get("app") == APP_NAME and data.get("version") == APP_VERSION:
                    return url
        except Exception:
            continue
    return None


def choose_port(start: int = 8765, end: int = 8775) -> int:
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise RuntimeError(f"Nenhuma porta livre entre {start} e {end}.")


def wait_ready(url: str, proc: subprocess.Popen, timeout: float = 60.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            return False
        try:
            with urllib.request.urlopen(url + "/api/status", timeout=1.25) as response:
                if 200 <= response.status < 500:
                    return True
        except Exception:
            time.sleep(0.35)
    return False


def print_log_tail(max_chars: int = 12000) -> None:
    print("\n===== LOG DO SERVIDOR =====")
    try:
        text = SERVER_LOG.read_text(encoding="utf-8", errors="replace")
        print(text[-max_chars:] if text else "(log vazio)")
    except Exception as exc:
        print(f"Falha ao ler log: {exc}")
    print("===========================\n")


def main() -> int:
    current = existing_jrs()
    if current:
        browser_url = f"{current}/?v={APP_VERSION}&launch={int(time.time())}"
        print(f"[JRS] O Prospector {APP_VERSION} já está aberto: {current}", flush=True)
        webbrowser.open(browser_url)
        return 0

    port = choose_port()
    url = f"http://127.0.0.1:{port}"

    print(f"[JRS] Porta local: {port}", flush=True)
    print("[JRS] Iniciando servidor FastAPI...", flush=True)

    with SERVER_LOG.open("w", encoding="utf-8", errors="replace") as log:
        proc = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                str(port),
                "--log-level",
                "info",
            ],
            cwd=ROOT,
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        if not wait_ready(url, proc):
            print("[ERRO] O servidor não respondeu dentro do prazo.", flush=True)
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
            print_log_tail()
            return 1

        print(f"[OK] Servidor pronto: {url}", flush=True)
        browser_url = f"{url}/?v={APP_VERSION}&launch={int(time.time())}"
        opened = webbrowser.open(browser_url)
        if opened:
            print("[OK] Navegador solicitado ao sistema.", flush=True)
        else:
            print("[AVISO] Não consegui abrir o navegador automaticamente.", flush=True)
            print(f"[JRS] Abra manualmente: {url}", flush=True)

        print("[JRS] Mantenha esta janela aberta enquanto usar o Prospector.", flush=True)
        print("[JRS] Para encerrar, pressione CTRL+C.", flush=True)

        try:
            return proc.wait()
        except KeyboardInterrupt:
            print("\n[JRS] Encerrando...", flush=True)
            proc.terminate()
            try:
                return proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                return proc.wait()


if __name__ == "__main__":
    raise SystemExit(main())
