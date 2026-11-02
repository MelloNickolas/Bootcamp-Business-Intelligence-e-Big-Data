"""Gera vendas FICTÍCIAS (01/08 a 31/10/2026) para testar a planilha, o tratamento e o painel.

Nada aqui é dado real da Virtuau Modas. Perfil usado, a partir da conversa com a proprietária:
cerca de 20 vendas por semana, peças de R$ 50 a R$ 200, mais tops e cropped, pedidos por
WhatsApp e Instagram, fiado cobrado no fim do mês e promoções em datas comemorativas.
"""
import random
from datetime import date, timedelta

ORIGENS = (["WhatsApp"] * 55 + ["Instagram"] * 40 + ["Caderninho"] * 5)
TIPOS = (["Top"] * 28 + ["Cropped"] * 26 + ["Blusa"] * 12 + ["Body"] * 8 + ["Vestido"] * 10
         + ["Saia"] * 5 + ["Short"] * 5 + ["Calça"] * 4 + ["Conjunto"] * 2)
PRECO = {"Top": (50, 110), "Cropped": (50, 100), "Blusa": (60, 130), "Body": (70, 130),
         "Vestido": (110, 200), "Saia": (80, 150), "Short": (70, 130), "Calça": (100, 190),
         "Conjunto": (130, 200)}
PAGAMENTOS = ["Pix"] * 45 + ["Cartão"] * 28 + ["Dinheiro"] * 5 + ["Fiado"] * 22
EVENTOS = {  # data inicial, data final, evento, chance de a venda cair nele
    (date(2026, 8, 3), date(2026, 8, 9)): ("Dia dos Pais", 0.35),
    (date(2026, 9, 12), date(2026, 9, 15)): ("Dia do Cliente", 0.5),
    (date(2026, 10, 8), date(2026, 10, 12)): ("Dia das Crianças", 0.3),
}


def fim_do_mes_seguinte(d):
    primeiro = (d.replace(day=1) + timedelta(days=32)).replace(day=1)
    return (primeiro + timedelta(days=32)).replace(day=1) - timedelta(days=1)


def gerar(seed=2026, hoje=date(2026, 10, 31)):
    rnd = random.Random(seed)
    inicio, linhas = date(2026, 8, 1), []
    d = inicio
    while d <= hoje:
        # sextas, sábados e domingos mais movimentados; ~20 vendas por semana
        base = {0: 2.2, 1: 2.4, 2: 2.8, 3: 2.8, 4: 3.6, 5: 3.8, 6: 3.0}[d.weekday()]
        n = max(0, round(rnd.gauss(base, 1.2)))
        for _ in range(n):
            tipo = rnd.choice(TIPOS)
            valor = round(rnd.randint(*PRECO[tipo]) // 5 * 5 + rnd.choice([0, 0, 4.9, 9.9]), 2)
            valor = min(max(valor, 50), 200)
            evento = "Nenhum"
            for (ini, fim), (nome, chance) in EVENTOS.items():
                if ini <= d <= fim and rnd.random() < chance:
                    evento = nome
            if evento == "Nenhum" and rnd.random() < 0.06:
                evento = "Promoção de peça parada"
            forma = rnd.choice(PAGAMENTOS)
            situacao = prevista = None
            pago = d  # à vista (Pix, cartão, dinheiro): paga no mesmo dia da venda
            if forma == "Fiado":
                pago = None
                pago = None
                prevista = fim_do_mes_seguinte(d) if d.day > 20 else (d.replace(day=28))
                prevista = max(prevista, d + timedelta(days=7))
                if prevista < hoje and rnd.random() < 0.9:
                    situacao, pago = "Pago", prevista + timedelta(days=rnd.randint(-2, 6))
                    pago = min(pago, hoje)
                else:
                    situacao = "Em aberto"
            linhas.append((d, rnd.choice(ORIGENS), tipo, valor, forma, situacao, prevista, pago, evento))
        d += timedelta(days=1)
    return linhas


if __name__ == "__main__":
    v = gerar()
    print(len(v), "vendas fictícias")
