# Lakehouse de Varejo — TCC

Arquitetura aberta de **Data Lakehouse aplicada ao varejo**, com comparação
experimental entre **Delta Lake** e **Apache Iceberg** sobre **Apache Spark**.

> Trabalho de Conclusão de Curso — Ciência da Computação, UNIP (2027).
> Autor: Mateus Lopes.

## Objetivo

Avaliar, com experimentos reproduzíveis e dados sintéticos de varejo, como dois
formatos de tabela aberta (Delta Lake e Iceberg) se comportam em um cenário
típico de analytics de varejo: ingestão de vendas, consultas analíticas,
atualizações (upserts), evolução de schema e viagem no tempo (time travel).

**Pergunta de pesquisa (rascunho):** para uma carga de trabalho analítica de
varejo de pequeno/médio porte, quais são as diferenças práticas entre Delta Lake
e Apache Iceberg em desempenho de consulta, custo de escrita/atualização e
facilidade operacional, usando apenas tecnologias open source?

## Stack (versões-alvo)

| Componente | Versão-alvo | Observação |
|------------|-------------|------------|
| Apache Spark | 4.1 | Denominador comum de compatibilidade Delta × Iceberg |
| Delta Lake | 4.5.0 | `delta-iceberg` (UniForm) suporta Spark 4.1 |
| Apache Iceberg | 1.12.0 | Runtime Spark 4.1 |
| Python | 3.11+ | Geração de dados e scripts |
| Docker Compose | — | Ambiente reproduzível |

> As versões serão revalidadas no início dos experimentos; compatibilidade entre
> Spark, Delta e Iceberg muda a cada release.

## Dados

Apenas **dados sintéticos** gerados por script (`src/gerar_dados_sinteticos.py`),
simulando vendas de varejo (lojas, produtos, itens, datas, valores). Nenhum dado
real ou corporativo é usado neste repositório.

## Estrutura

```
lakehouse-varejo-tcc/
├── docs/
│   ├── arquitetura.md        # Desenho da arquitetura e decisões
│   └── roteiro-benchmark.md  # Protocolo dos experimentos Delta vs Iceberg
├── src/
│   └── gerar_dados_sinteticos.py
├── benchmarks/               # Scripts e resultados dos experimentos
├── tests/
├── docker-compose.yml
└── requirements.txt
```

## Como começar

```bash
# 1. Gerar uma amostra de dados sintéticos (CSV em data/)
python src/gerar_dados_sinteticos.py --linhas 100000 --seed 42

# 2. Subir o ambiente Spark (quando o compose estiver completo)
docker compose up -d
```

## Status

🚧 Em construção — esqueleto inicial criado em dez/2026. Experimentos previstos
para 2027. Veja `docs/roteiro-benchmark.md` para o protocolo planejado.
