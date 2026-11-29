"""Verifica que o JavaScript do app não tem erros de sintaxe (um erro aqui deixaria o app em branco)."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node não instalado")


def _checar(codigo: str, tmp_path: Path):
    f = tmp_path / "x.js"
    f.write_text(codigo, encoding="utf-8")
    r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_script_do_index(tmp_path):
    html = (RAIZ / "index.html").read_text(encoding="utf-8")
    blocos = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S)
    assert blocos, "nenhum <script> encontrado"
    _checar("\n".join(blocos), tmp_path)


def test_service_worker(tmp_path):
    _checar((RAIZ / "service-worker.js").read_text(encoding="utf-8"), tmp_path)


def test_ficheiros_do_app_existem():
    for nome in ("manifest.json", "icon-192.png", "icon-512.png"):
        assert (RAIZ / nome).exists(), nome
