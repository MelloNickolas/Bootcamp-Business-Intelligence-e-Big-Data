"""Gera o modelo da planilha de vendas da Virtuau Modas (Dados/Virtuau_Vendas_Modelo.xlsx).

Abas:
- Vendas: a proprietária digita (listas suspensas, sem nomes de clientes).
- Tratada: saída do scripts/tratamento.py, lida pelo Looker Studio.
- Listas: opções das listas suspensas (editáveis).
- Instruções: passo a passo para o celular.
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

SAIDA = Path(__file__).resolve().parent.parent / "Dados" / "Virtuau_Vendas_Modelo.xlsx"
VENDAS = []
if "--ficticio" in sys.argv:  # python scripts/gerar_planilha.py --ficticio
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from gerar_dados_ficticios import gerar
    VENDAS = gerar()
    SAIDA = SAIDA.with_name("Virtuau_Vendas_Base.xlsx")
LINHAS = 1000

LISTAS = {
    "Origem": ["WhatsApp", "Instagram", "Caderninho", "Outro"],
    "Tipo de peça": ["Top", "Cropped", "Blusa", "Body", "Vestido", "Saia", "Short", "Calça", "Conjunto", "Outro"],
    "Forma de pagamento": ["Pix", "Cartão", "Dinheiro", "Fiado"],
    "Situação do fiado": ["Em aberto", "Pago"],
    "Evento": ["Nenhum", "Promoção de peça parada", "Black Friday", "Dia das Mães", "Dia dos Namorados",
               "Dia dos Pais", "Dia do Cliente", "Dia das Crianças", "Natal", "Outro"],
}

VERDE = PatternFill("solid", fgColor="0A5C36")
CINZA = PatternFill("solid", fgColor="E8E8E8")
BRANCO = Font(bold=True, color="FFFFFF")

wb = Workbook()

# ---------- Listas ----------
ws_l = wb.active
ws_l.title = "Listas"
ref = {}
for col, (nome, itens) in enumerate(LISTAS.items(), start=1):
    c = ws_l.cell(row=1, column=col, value=nome)
    c.fill, c.font = VERDE, BRANCO
    for i, item in enumerate(itens, start=2):
        ws_l.cell(row=i, column=col, value=item)
    letra = ws_l.cell(row=1, column=col).column_letter
    ref[nome] = '"' + ",".join(itens) + '"'  # lista direta: importa no Google Sheets sem quebrar
    ws_l.column_dimensions[letra].width = 26

# ---------- Vendas ----------
ws = wb.create_sheet("Vendas", 0)
cab = ["ID", "Data da venda", "Origem", "Tipo de peça", "Valor (R$)", "Forma de pagamento",
       "Situação do fiado", "Data prevista de pagamento", "Data do pagamento", "Evento", "Faixa de preço"]
for i, t in enumerate(cab, start=1):
    c = ws.cell(row=1, column=i, value=t)
    c.fill, c.font = VERDE, BRANCO
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
ws.row_dimensions[1].height = 34
for i, w in enumerate([7, 14, 14, 16, 12, 18, 16, 18, 16, 24, 14], start=1):
    ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = w
ws.freeze_panes = "A2"

for r in range(2, LINHAS + 2):
    ws.cell(row=r, column=1, value=f"=IF(B{r}=\"\",\"\",ROW()-1)")
    ws.cell(row=r, column=2).number_format = "dd/mm/yyyy"
    ws.cell(row=r, column=5).number_format = '"R$" #,##0.00'
    ws.cell(row=r, column=8).number_format = "dd/mm/yyyy"
    ws.cell(row=r, column=9).number_format = "dd/mm/yyyy"
    ws.cell(row=r, column=11, value=(
        f'=IF(E{r}="","",IF(E{r}<80,"R$ 50-79",IF(E{r}<110,"R$ 80-109",'
        f'IF(E{r}<150,"R$ 110-149","R$ 150+"))))'))
    ws.cell(row=r, column=1).fill = CINZA
    ws.cell(row=r, column=11).fill = CINZA

fim = LINHAS + 1
def lista(col, nome):
    dv = DataValidation(type="list", formula1=ref[nome], allow_blank=True, showErrorMessage=True,
                        errorTitle="Opção inválida", error="Escolha uma opção da lista.")
    ws.add_data_validation(dv)
    dv.add(f"{col}2:{col}{fim}")
lista("C", "Origem"); lista("D", "Tipo de peça"); lista("F", "Forma de pagamento")
lista("G", "Situação do fiado"); lista("J", "Evento")

dv_data = DataValidation(type="date", operator="greaterThan", formula1="43831", allow_blank=True,
                         showErrorMessage=True, errorTitle="Data inválida", error="Digite uma data, ex.: 31/10/2026.")
ws.add_data_validation(dv_data)
for col in "BHI":
    dv_data.add(f"{col}2:{col}{fim}")
dv_val = DataValidation(type="decimal", operator="greaterThan", formula1="0", allow_blank=True,
                        showErrorMessage=True, errorTitle="Valor inválido", error="Digite o valor da venda, maior que zero.")
ws.add_data_validation(dv_val)
dv_val.add(f"E2:E{fim}")

# ---------- Tratada ----------
ws_t = wb.create_sheet("Tratada")
cab_t = ["id", "data", "ano_mes", "dia_semana", "origem", "tipo_peca", "faixa_preco", "valor",
         "forma_pagamento", "eh_fiado", "situacao_fiado", "dias_em_aberto", "valor_em_aberto", "evento"]
for i, t in enumerate(cab_t, start=1):
    c = ws_t.cell(row=1, column=i, value=t)
    c.fill, c.font = VERDE, BRANCO
    ws_t.column_dimensions[c.column_letter].width = 18
ws_t["A3"] = "Esta aba é calculada por fórmulas (scripts/formulas_aba_tratada.md). Não digite aqui."
ws_t["A3"].font = Font(italic=True, color="888888")

# ---------- Instruções ----------
ws_i = wb.create_sheet("Instruções", 0)
ws_i.column_dimensions["A"].width = 100
linhas = [
    ("COMO REGISTRAR UMA VENDA (pelo celular)", True),
    ("", False),
    ("1. Abra a aba Vendas e vá para a primeira linha vazia.", False),
    ("2. Digite a data da venda (ex.: 31/10/2026).", False),
    ("3. Escolha na lista a origem do pedido (WhatsApp, Instagram ou Caderninho) e o tipo da peça.", False),
    ("4. Digite o valor, só o número (ex.: 89,90).", False),
    ("5. Escolha a forma de pagamento. Se for Fiado, preencha também a data prevista de pagamento", False),
    ("   e deixe a situação como Em aberto.", False),
    ("6. Quando o cliente pagar o fiado, mude a situação para Pago e preencha a data do pagamento.", False),
    ("7. Se a venda foi numa promoção ou data comemorativa, escolha o evento. Se não, deixe Nenhum.", False),
    ("", False),
    ("As colunas ID e Faixa de preço (em cinza) se preenchem sozinhas.", False),
    ("NÃO escreva o nome do cliente em nenhum campo. Os dados são usados sem identificar ninguém.", True),
    ("", False),
    ("EXEMPLO", True),
    ("Data 28/10/2026 | WhatsApp | Cropped | R$ 89,90 | Fiado | Em aberto | previsto 30/11/2026 | Nenhum", False),
]
for i, (t, negrito) in enumerate(linhas, start=1):
    c = ws_i.cell(row=i, column=1, value=t)
    c.alignment = Alignment(wrap_text=True)
    if negrito:
        c.font = Font(bold=True, size=12, color="0A5C36")

for r, v in enumerate(VENDAS, start=2):
    for col, valor in zip((2, 3, 4, 5, 6, 7, 8, 9, 10), v):
        ws.cell(row=r, column=col, value=valor)

SAIDA.parent.mkdir(exist_ok=True)
wb.save(SAIDA)
print("salvo em", SAIDA)
