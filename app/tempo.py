"""Data e hora do site.

O banco guarda as datas em UTC, o horário universal (o mesmo do servidor do
PythonAnywhere). Na hora de mostrar, os filtros "data" e "data_hora" convertem
para o horário de Brasília. O Brasil não tem mais horário de verão, então
Brasília é sempre UTC-3 e não precisa de biblioteca de fusos.
"""
from datetime import datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))


def agora():
    """Hora atual em UTC, sem fuso (é assim que o SQLite guarda)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def em_brasilia(momento):
    """Uma data guardada em UTC, no horário de Brasília."""
    return momento.replace(tzinfo=timezone.utc).astimezone(BRASILIA)


def data(momento):
    """Filtro dos templates. Ex.: {{ resultado.criado_em | data }} -> 26/11/2026"""
    return em_brasilia(momento).strftime("%d/%m/%Y")


def data_hora(momento):
    """Filtro dos templates. Ex.: {{ recado.criado_em | data_hora }} -> 26/11/2026 às 23:32"""
    return em_brasilia(momento).strftime("%d/%m/%Y às %H:%M")
