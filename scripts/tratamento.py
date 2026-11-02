"""Trata a aba Vendas da planilha e gera a base para o painel.

Uso:
    python scripts/tratamento.py caminho/da/planilha.xlsx            # lê a aba Vendas
    python scripts/tratamento.py vendas.csv                          # CSV exportado do Sheets
    python scripts/tratamento.py planilha.xlsx -o Dados/vendas_tratadas.csv

Saída: CSV com as colunas da aba Tratada (importar nela, o Looker Studio lê dali).
"""
import argparse
from pathlib import Path

import pandas as pd

COLUNAS = {
    "Data da venda": "data",
    "Origem": "origem",
    "Tipo de peça": "tipo_peca",
    "Valor (R$)": "valor",
    "Forma de pagamento": "forma_pagamento",
    "Situação do fiado": "situacao_fiado",
    "Data prevista de pagamento": "data_prevista",
    "Data do pagamento": "data_pagamento",
    "Evento": "evento",
    "Cliente": "cliente",  # opcional: só existe na planilha da proprietária
}
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]


def faixa(v):
    if v < 80:
        return "R$ 50-79"
    if v < 110:
        return "R$ 80-109"
    if v < 150:
        return "R$ 110-149"
    return "R$ 150+"


def ler(caminho: Path) -> pd.DataFrame:
    if caminho.suffix.lower() == ".csv":
        return pd.read_csv(caminho)
    return pd.read_excel(caminho, sheet_name="Vendas")


def tratar(bruto: pd.DataFrame, hoje=None) -> pd.DataFrame:
    hoje = pd.Timestamp(hoje or pd.Timestamp.today().normalize())
    cols = [c for c in COLUNAS if c in bruto.columns]
    df = bruto[cols].rename(columns=COLUNAS)
    if "cliente" not in df:
        df["cliente"] = pd.NA
    df = df.dropna(subset=["data", "valor"]).copy()  # linhas vazias do modelo

    df["data"] = pd.to_datetime(df["data"], dayfirst=True, errors="coerce")
    for c in ("data_prevista", "data_pagamento"):
        df[c] = pd.to_datetime(df[c], dayfirst=True, errors="coerce")
    if df["valor"].dtype == object:  # "89,90" digitado como texto
        df["valor"] = (df["valor"].astype(str).str.replace("R$", "", regex=False)
                       .str.replace(".", "", regex=False).str.replace(",", ".", regex=False).str.strip())
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df = df.dropna(subset=["data", "valor"])

    for c in ("origem", "tipo_peca", "forma_pagamento", "situacao_fiado", "evento", "cliente"):
        df[c] = df[c].astype("string").str.strip()
    df["evento"] = df["evento"].fillna("Nenhum")
    df = df.drop_duplicates()

    df = df.sort_values("data").reset_index(drop=True)
    df.insert(0, "id", df.index + 1)
    df["ano_mes"] = df["data"].dt.strftime("%Y-%m")
    df["dia_semana"] = df["data"].dt.day_of_week.map(lambda i: DIAS[i])
    df["faixa_preco"] = df["valor"].map(faixa)
    df["eh_fiado"] = df["forma_pagamento"].eq("Fiado")
    sit = df["situacao_fiado"].where(df["eh_fiado"])
    df["situacao_fiado"] = sit.fillna("Em aberto").where(df["eh_fiado"], "Não é fiado")
    df.loc[df["eh_fiado"] & df["data_pagamento"].notna(), "situacao_fiado"] = "Pago"
    aberto = df["eh_fiado"] & df["situacao_fiado"].eq("Em aberto")
    df["dias_em_aberto"] = (hoje - df["data"]).dt.days.where(aberto)
    df["valor_em_aberto"] = df["valor"].where(aberto, 0.0)

    ordem = ["id", "data", "ano_mes", "dia_semana", "origem", "tipo_peca", "faixa_preco", "valor",
             "forma_pagamento", "eh_fiado", "situacao_fiado", "dias_em_aberto", "valor_em_aberto", "evento", "cliente"]
    return df[ordem]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada", type=Path)
    ap.add_argument("-o", "--saida", type=Path, default=Path("Dados/vendas_tratadas.csv"))
    args = ap.parse_args()

    df = tratar(ler(args.entrada))
    args.saida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.saida, index=False, date_format="%d/%m/%Y")
    print(f"{len(df)} vendas tratadas -> {args.saida}")
    print(f"Fiado em aberto: R$ {df['valor_em_aberto'].sum():,.2f}")


if __name__ == "__main__":
    main()
