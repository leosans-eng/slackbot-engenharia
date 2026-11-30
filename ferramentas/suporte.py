"""Mensagens de falha que só o suporte resolve.

O usuário recebe uma frase simples e um código para repassar.
O detalhe técnico vai só para o log, junto com o mesmo código.
"""

from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


def falha_para_suporte(frase: str, codigo: str, detalhe_log: str) -> str:
    """Registra o detalhe no log e devolve o texto que o usuário vê."""
    logger.error("[%s] %s", codigo, detalhe_log)
    return f"{frase} Avise o suporte e informe o código {codigo}."
