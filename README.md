<div align="center">

# 📊 Painel de BI para a Virtuau Modas

**Vendas e fiados de uma loja real, reunidos em uma base única e em um painel que se abre no celular.**

![Status](https://img.shields.io/badge/status-em%20andamento-yellow)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-base%20de%20dados-34A853?logo=googlesheets&logoColor=white)
![Looker Studio](https://img.shields.io/badge/Looker%20Studio-painel-4285F4?logo=looker&logoColor=white)
![UNISAGRADO](https://img.shields.io/badge/UNISAGRADO-Bootcamp%20BI%20e%20Big%20Data-0A5C36)

</div>

---

## 📌 Sobre o projeto

Projeto extensionista do **Bootcamp Business Intelligence e Big Data** (UNISAGRADO, Ciência da Computação EAD, 2026/2). A regra do módulo é resolver uma necessidade **real** de uma organização real, então o trabalho é feito com a **Virtuau Modas**, uma loja online de roupas femininas de Macatuba/SP.

### O problema

| Hoje, na loja | Consequência |
|---|---|
| Os pedidos chegam por **WhatsApp**, **Instagram** e **caderninho** | Não existe uma fonte única de dados |
| O fiado é marcado com etiqueta no WhatsApp e cobrado no fim do mês | É difícil saber quanto há a receber e de quem cobrar primeiro |
| Promoções acontecem em peças paradas e em datas comemorativas | A decisão é feita no olho, sem números |
| Cerca de 20 vendas por semana, peças de R$ 50 a R$ 200, sem produto fixo | O mix muda o tempo todo e dificulta a reposição |

### A solução

Uma **base única de vendas e fiados** que a proprietária alimenta pelo celular, tratada automaticamente por fórmulas e exibida em um **painel interativo** que ela abre a qualquer hora, sem mudar a rotina de anotar cada venda na hora.

O painel deve ajudar a responder:

- 🛍️ O que mais vende (tipo de peça, faixa de preço, origem do pedido)?
- 💸 Quanto há de fiado a receber e há quanto tempo?
- 🏷️ Quais peças estão paradas e merecem promoção?
- 📅 Quais datas e semanas vendem mais?
- 🔁 O que vale repor?

---

## 🧭 Como funciona

```mermaid
flowchart LR
    A["📱 Proprietária registra<br/>cada venda no Google Sheets"] --> B["🗂️ Aba de digitação<br/>(dados brutos)"]
    B --> C["⚙️ Fórmulas do Sheets<br/>(sem ninguém rodar nada)"]
    C --> D["🗂️ Aba Tratada<br/>(dados prontos)"]
    D --> E["📊 Looker Studio / Data Studio<br/>painel interativo"]
    E --> F["📱 Proprietária consulta<br/>pelo celular"]
```

**Tudo é automático.** A Flaviane só digita na aba `Vendas`. A aba `Tratada` se recalcula sozinha por fórmulas ([scripts/formulas_aba_tratada.md](scripts/formulas_aba_tratada.md)), e o painel lê essa aba e se atualiza em minutos, sem script nem intervenção. O Python (`scripts/tratamento.py`) fica como apoio: faz a análise exploratória e valida que as fórmulas dão o mesmo resultado.

---

## 🗃️ Modelo de dados

Uma linha por venda. A planilha real da proprietária pode ter uma coluna de cliente, que é privada e **nunca** vai para este repositório.

| Campo (aba Vendas) | Descrição |
|---|---|
| Data da venda | Quando a venda aconteceu |
| Origem | WhatsApp, Instagram ou caderninho |
| Tipo de peça | Top, cropped, vestido etc. |
| Valor (R$) | Valor da venda |
| Forma de pagamento | Pix, cartão, dinheiro ou fiado |
| Situação do fiado | Em aberto ou pago |
| Data prevista / do pagamento | Controle de cobrança do fiado |
| Evento | Black Friday, data comemorativa ou nenhum |
| Faixa de preço | Calculada sozinha a partir do valor |

A aba **Tratada** (calculada por fórmulas) acrescenta mês, dia da semana, se é fiado, dias em aberto e valor em aberto.

---

## 🖼️ A planilha

> As imagens usam **dados fictícios** (267 vendas de 01/08 a 31/10/2026), gerados só para montar e testar o painel. Não são dados reais da Virtuau Modas.

**Aba Instruções:** passo a passo para a proprietária registrar uma venda pelo celular.

![Aba Instruções da planilha](Readme%20Assets/01-planilha-instrucoes.png)

**Aba Vendas:** uma linha por venda, com listas suspensas para evitar erro de digitação. As colunas ID e Faixa de preço se preenchem sozinhas.

![Aba Vendas da planilha](Readme%20Assets/02-planilha-vendas.png)

---

## 📊 O painel

> As imagens abaixo usam **dados fictícios**. O painel real da loja é privado e só a proprietária e o autor têm acesso.

O painel é feito no Data Studio (antigo Looker Studio), lê a aba `Tratada` e se atualiza sozinho em poucos minutos a cada venda digitada.

**O que ele mostra**

| Bloco | Para que serve |
|---|---|
| Vendas, Faturamento e Fiado em aberto | Visão rápida dos números do período |
| Vendas por mês | Ver se a loja está crescendo ou caindo |
| Faturamento por dia da semana | Saber em que dias vender mais e quando divulgar |
| Origem dos pedidos | Comparar WhatsApp, Instagram e caderninho |
| Fiado em aberto por cliente, com total | Saber quem cobrar primeiro e quanto há a receber |
| Filtro de mês | Ver os números de um mês específico |

**Visão geral no computador**

![Visão geral do painel no computador](Readme%20Assets/03-Dashboard-Overview.png)

**Visão no celular**, que é como a proprietária consulta no dia a dia:

![Painel aberto no celular](Readme%20Assets/04-Dashboard-Mobile.jpeg)

---

## 🗓️ Plano e status

| Etapa | O que será feito | Prazo | Status |
|---|---|---|---|
| 1 | Contato e levantamento com a proprietária, autorização de uso dos dados | 25/10/2026 | ✅ Concluída |
| 2 | Planilha única e digitação de 3 meses de caderninho; primeira versão mostrada à proprietária | em andamento | 🔄 Planilha no Google Sheets, base fictícia e script de tratamento prontos; falta a digitação dos dados reais |
| 3 | Tratamento dos dados (fórmulas na aba Tratada) e análise exploratória em Python (pandas) | até 15/11/2026 | ✅ Tratamento automático pronto; análise exploratória pendente |
| 4 | Painel em Looker Studio e ajustes com o retorno da proprietária | até 25/11/2026 | 🔄 Painel montado e automático; falta o retorno da proprietária |
| 5 | Relatório final, código-fonte e apresentação | entrega 03/12, apresentação 04 ou 05/12 | ⏳ Pendente |

**Entregas do módulo**

- **Entrega 1** (proposta, 06/11/2026): ✅ entregue. [Relatório-Inicial](Relatórios%20de%20Entrega/Relatório-Inicial.docx)
- **Entrega 2** (relatório final, 03/12/2026): [Relatório-Final](Relatórios%20de%20Entrega/Relatório-Final.docx), em preenchimento

---

## 🛠️ Tecnologias

| Uso | Ferramenta |
|---|---|
| Registro das vendas | Google Sheets |
| Tratamento automático | Fórmulas do Google Sheets (aba Tratada) |
| Análise e validação | Python, pandas |
| Painel interativo | Looker Studio |
| Contato com a proprietária | WhatsApp |
| Versionamento | Git e GitHub |

> O Looker Studio foi renomeado para **Data Studio** pelo Google; é a mesma ferramenta.

> **Por que não Power BI?** Compartilhar o painel com a proprietária exigiria licença Pro dos dois lados e e-mail institucional. O Looker Studio é gratuito, abre bem no celular e se atualiza sozinho.

---

## 📁 Estrutura do repositório

```text
.
├── README.md
├── .gitignore                        # impede dados reais de irem para o GitHub
├── requirements.txt
├── Dados/
│   ├── Virtuau_Vendas_Modelo.xlsx    # modelo vazio (abas Instruções, Vendas, Tratada, Listas)
│   └── Virtuau_Vendas_Base.xlsx      # mesma planilha com 267 vendas FICTÍCIAS, para testes
├── scripts/
│   ├── gerar_planilha.py             # gera o modelo (use --ficticio para gerar a base de teste)
│   ├── gerar_dados_ficticios.py      # vendas fictícias de ago a out/2026
│   ├── formulas_aba_tratada.md       # fórmulas que tratam os dados dentro do Sheets
│   ├── tratamento.py                 # versão em Python do tratamento (análise e conferência)
│   └── validar_tratada.py            # confere se as fórmulas batem com o Python
├── Readme Assets/                    # imagens usadas neste README
└── Relatórios de Entrega/
    ├── Relatório-Inicial.docx        # Entrega 1 (proposta)
    ├── Relatório-Final.docx          # Entrega 2 (em preenchimento)
    └── Conversas com Empresa/        # evidência do contato inicial
```

### Montar o tratamento no Sheets

Cole as fórmulas de [scripts/formulas_aba_tratada.md](scripts/formulas_aba_tratada.md) na linha 2 da aba `Tratada`, uma por coluna. Daí em diante a aba se atualiza sozinha a cada venda digitada, e o painel lê dela.

### Conferir com o Python (opcional)

```bash
pip install -r requirements.txt
python scripts/tratamento.py caminho/da/planilha.xlsx -o Dados/vendas_tratadas.csv
python scripts/validar_tratada.py caminho/da/planilha.xlsx Dados/tratada_sheets.csv
```

`tratamento.py` faz o mesmo tratamento em pandas (remove linhas vazias e duplicadas, converte datas e valores, calcula faixa de preço, dia da semana e fiado em aberto). `validar_tratada.py` compara o resultado com a aba `Tratada` exportada em CSV e confirma que as fórmulas batem com o Python. Os dados reais da loja não ficam no repositório, só o modelo vazio e a base fictícia.

---

## 🔒 Privacidade

- A planilha e o painel reais ficam no Drive da proprietária e só ela e o autor têm acesso. Elas podem conter o nome dos clientes.
- Os arquivos de `Dados/` e as imagens deste README são **fictícios**, criados para teste. Dados reais ficam fora do GitHub (`.gitignore`).
- Prints do painel real, com nomes de clientes, não são publicados aqui.
- A proprietária autorizou o uso dos dados, a citação da loja e da cidade (Macatuba) no relatório e o retorno sobre o painel antes da entrega final.
- Este repositório não publica dados identificáveis de clientes nem da proprietária.

---

## 👤 Autor

**Nickolas Passos Homem de Mello**
Ciência da Computação (EAD), UNISAGRADO. Grupo 4, desenvolvido apenas por mim.
Professor responsável: Roque Maitino Neto.

[GitHub: MelloNickolas](https://github.com/MelloNickolas)
