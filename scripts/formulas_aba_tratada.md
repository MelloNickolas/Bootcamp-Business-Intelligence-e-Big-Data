# Fórmulas da aba Tratada

A aba `Tratada` faz sozinha o que o `scripts/tratamento.py` faz: lê a aba `Vendas` e devolve só as
linhas preenchidas (com data e valor). Cada linha nova digitada em `Vendas` aparece aqui e no Looker Studio.

Cole **uma fórmula por coluna, sempre na linha 2** (o cabeçalho já está na linha 1). Elas se espalham
para baixo sozinhas. Não digite nada abaixo delas.

> Separadores: abaixo usei `;`, que é o padrão do Google Sheets em português do Brasil. Se a sua planilha
> estiver em outro idioma, troque `;` por `,`.

Condição usada em todas: linha preenchida = data (coluna B) e valor (coluna E) não vazios.

| Coluna | Cabeçalho | Fórmula (linha 2) |
|---|---|---|
| A | id | `=IFERROR(SEQUENCE(ROWS(FILTER(Vendas!$B$2:$B$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))))` |
| B | data | `=IFERROR(FILTER(Vendas!$B$2:$B$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| C | ano_mes | `=IFERROR(FILTER(ARRAYFORMULA(TEXT(Vendas!$B$2:$B$1001;"yyyy-mm"));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| D | dia_semana | `=IFERROR(FILTER(ARRAYFORMULA(REGEXREPLACE(TEXT(Vendas!$B$2:$B$1001;"dddd");"-feira";""));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| E | origem | `=IFERROR(FILTER(Vendas!$C$2:$C$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| F | tipo_peca | `=IFERROR(FILTER(Vendas!$D$2:$D$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| G | faixa_preco | `=IFERROR(FILTER(Vendas!$K$2:$K$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| H | valor | `=IFERROR(FILTER(Vendas!$E$2:$E$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| I | forma_pagamento | `=IFERROR(FILTER(Vendas!$F$2:$F$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| J | eh_fiado | `=IFERROR(FILTER(ARRAYFORMULA(Vendas!$F$2:$F$1001="Fiado");(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| K | situacao_fiado | `=IFERROR(FILTER(ARRAYFORMULA(IF(Vendas!$F$2:$F$1001<>"Fiado";"Não é fiado";IF((Vendas!$I$2:$I$1001<>"")+(Vendas!$G$2:$G$1001="Pago");"Pago";"Em aberto")));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| L | dias_em_aberto | `=IFERROR(FILTER(ARRAYFORMULA(IF((Vendas!$F$2:$F$1001="Fiado")*(Vendas!$I$2:$I$1001="")*(Vendas!$G$2:$G$1001<>"Pago");TODAY()-Vendas!$B$2:$B$1001;""));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| M | valor_em_aberto | `=IFERROR(FILTER(ARRAYFORMULA(IF((Vendas!$F$2:$F$1001="Fiado")*(Vendas!$I$2:$I$1001="")*(Vendas!$G$2:$G$1001<>"Pago");Vendas!$E$2:$E$1001;0));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| N | evento | `=IFERROR(FILTER(ARRAYFORMULA(IF(Vendas!$J$2:$J$1001="";"Nenhum";Vendas!$J$2:$J$1001));(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |
| O | cliente | `=IFERROR(FILTER(Vendas!$L$2:$L$1001;(Vendas!$B$2:$B$1001<>"")*(Vendas!$E$2:$E$1001<>"")))` |

A coluna `cliente` é opcional e só existe na planilha real da proprietária. Nunca publique essa coluna.

Formate as colunas `data` como data (dd/mm/aaaa), `valor` e `valor_em_aberto` como moeda.

## Como conferir se está certo

1. Na planilha, baixe **só a aba Tratada** em CSV: **Arquivo, Fazer download, Valores separados por vírgulas (.csv)**
   com a aba Tratada aberta.
2. Salve em `Dados/reais/tratada_sheets.csv` e rode:
   ```bash
   python scripts/validar_tratada.py Dados/reais/vendas_reais.xlsx Dados/reais/tratada_sheets.csv
   ```
   O script roda o `tratamento.py` e compara com a aba. Se der "OK", as fórmulas fazem o mesmo que o Python.
