"""Configuração do Idebras (variáveis de ambiente)."""

from __future__ import annotations

import os
import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
OUTPUT_DIR = ROOT_DIR / "tmp" / "idebras"


def _require(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        from ferramentas.suporte import falha_para_suporte

        raise ValueError(
            falha_para_suporte(
                "O acesso do bot ao Idebras não está configurado.",
                "IDEBRAS-CONFIG",
                f"Variável {name} vazia ou ausente no .env.",
            )
        )
    return value


# --- Idebras (HTTP) ---
BASE_URL = os.getenv("BASE_URL", "http://andreserver:5050").rstrip("/")
LOGIN_URL = f"{BASE_URL}/Login"
FLUXO_URL = f"{BASE_URL}/FluxoTrabalho/ControleFluxoTrabalho"
PERICIA_FINALIZADA_URL = f"{BASE_URL}/PericiaJudicial/PericiaFinalizada"

LOGIN_USER = os.getenv("LOGIN_USER", "").strip()
LOGIN_PASS = os.getenv("LOGIN_PASS", "").strip()

# Canal/usuário fixo para envio automático de perícias finalizadas
# Também aceita vários IDs separados por vírgula
PERICIAS_CANAL = os.getenv("PERICIAS_CANAL", "").strip()
PERICIAS_HORARIO = os.getenv("PERICIAS_HORARIO", "").strip()

# Pasta de rede com PDFs da Revisão do Parecer
REVISAO_PARECER_DIR = Path(
    os.getenv(
        "REVISAO_PARECER_DIR",
        r"B:\ADILSON_ENGENHARIA\12. Revisão do Parecer",
    )
)

# Quem pode usar /revisao (Administradores)
REVISAO_USUARIOS_PADRAO = "U06QT81F88P,U060LFFTHPF"


def parse_destinos_slack(valor: str) -> list[str]:
    """Separa IDs de canal/usuário por vírgula ou ponto-e-vírgula."""
    if not valor or not valor.strip():
        return []
    partes = re.split(r"[,;]+", valor)
    return [p.strip() for p in partes if p.strip()]


REVISAO_USUARIOS = parse_destinos_slack(
    os.getenv("REVISAO_USUARIOS", REVISAO_USUARIOS_PADRAO)
)
REVISAO_CANAL = os.getenv("REVISAO_CANAL", "").strip() or REVISAO_USUARIOS_PADRAO
REVISAO_DOWNLOAD_INICIO = int(os.getenv("REVISAO_DOWNLOAD_INICIO", "8"))
REVISAO_DOWNLOAD_FIM = int(os.getenv("REVISAO_DOWNLOAD_FIM", "17"))


def require_credentials() -> tuple[str, str]:
    """Retorna (user, pass) do Idebras ou levanta ValueError."""
    user = LOGIN_USER or _require("LOGIN_USER")
    password = LOGIN_PASS or _require("LOGIN_PASS")
    return user, password


def owner_output_dir(owner_name: str, base: Path | None = None) -> Path:
    """Pasta de saída segura para o nome do proprietário."""
    safe = "".join(c if c.isalnum() or c in " -_" else "_" for c in owner_name)
    safe = " ".join(safe.split()).strip() or "proprietario"
    path = (base or OUTPUT_DIR) / safe
    path.mkdir(parents=True, exist_ok=True)
    return path


def pericias_output_dir(base: Path | None = None) -> Path:
    path = (base or OUTPUT_DIR) / "pericias"
    path.mkdir(parents=True, exist_ok=True)
    return path
