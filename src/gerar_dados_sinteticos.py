"""Gera dados sintéticos de vendas de varejo em CSV.

Uso:
    python src/gerar_dados_sinteticos.py --linhas 100000 --seed 42

Saída: data/vendas.csv com uma linha por item vendido.
Nenhum dado real é usado; lojas, produtos e valores são fictícios.
"""

import argparse
import csv
import os
import random
from datetime import date, timedelta

CATEGORIAS = {
    "mercearia": (3.0, 60.0),
    "bebidas": (4.0, 90.0),
    "limpeza": (5.0, 80.0),
    "higiene": (6.0, 120.0),
    "frios": (8.0, 150.0),
    "padaria": (2.0, 40.0),
}


def gerar(linhas, seed, destino):
    rng = random.Random(seed)
    lojas = [f"loja_{i:02d}" for i in range(1, 21)]
    produtos = []
    for categoria, (minimo, maximo) in CATEGORIAS.items():
        for i in range(1, 51):
            produtos.append(
                (f"{categoria}_{i:03d}", categoria, round(rng.uniform(minimo, maximo), 2))
            )

    inicio = date(2025, 1, 1)
    os.makedirs(os.path.dirname(destino) or ".", exist_ok=True)
    with open(destino, "w", newline="", encoding="utf-8") as arq:
        writer = csv.writer(arq)
        writer.writerow(
            ["id_venda", "data", "loja", "produto", "categoria",
             "quantidade", "preco_unitario", "valor_total"]
        )
        for id_venda in range(1, linhas + 1):
            produto, categoria, preco = rng.choice(produtos)
            quantidade = rng.randint(1, 12)
            # leve variação de preço ao longo do tempo
            preco_dia = round(preco * rng.uniform(0.9, 1.1), 2)
            writer.writerow(
                [
                    id_venda,
                    inicio + timedelta(days=rng.randint(0, 364)),
                    rng.choice(lojas),
                    produto,
                    categoria,
                    quantidade,
                    f"{preco_dia:.2f}",
                    f"{preco_dia * quantidade:.2f}",
                ]
            )
    print(f"{linhas} linhas escritas em {destino}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--linhas", type=int, default=100_000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--destino", default=os.path.join("data", "vendas.csv"))
    args = parser.parse_args()
    gerar(args.linhas, args.seed, args.destino)


if __name__ == "__main__":
    main()
