"""Compara a aba Tratada (fórmulas do Sheets, baixada em CSV) com o resultado do tratamento.py.

Uso: python scripts/validar_tratada.py planilha.xlsx tratada_sheets.csv
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tratamento import ler, tratar  # noqa: E402

def num(s):
    return pd.to_numeric(s.astype(str).str.replace("R$", "", regex=False).str.replace(".", "", regex=False)
                         .str.replace(",", ".", regex=False).str.strip(), errors="coerce")

py = tratar(ler(Path(sys.argv[1])))
sh = pd.read_csv(sys.argv[2]).dropna(how="all")
erros = []
if len(py) != len(sh):
    erros.append(f"linhas: python={len(py)} sheets={len(sh)}")
else:
    for c in ("ano_mes", "origem", "tipo_peca", "faixa_preco", "forma_pagamento", "situacao_fiado", "evento"):
        if not (py[c].astype(str).values == sh[c].astype(str).str.strip().values).all():
            erros.append(f"coluna {c} diferente")
    for c in ("valor", "valor_em_aberto"):
        if not ((py[c].values - num(sh[c]).values).__abs__() < 0.01).all():
            erros.append(f"coluna {c} diferente")
    if (py["dia_semana"].values != sh["dia_semana"].astype(str).str.strip().values).any():
        erros.append("coluna dia_semana diferente")
print("OK: Sheets e Python batem." if not erros else "DIFERENÇAS:\n- " + "\n- ".join(erros))
