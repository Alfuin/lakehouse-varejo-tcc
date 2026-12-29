# Arquitetura (rascunho)

## Visão geral

```
[Dados sintéticos CSV]
        |
        v
[Ingestão Spark] ---> [Camada Bronze: dados brutos]
        |
        v
[Transformação]  ---> [Camada Silver: dados limpos e tipados]
        |
        v
[Agregações]     ---> [Camada Gold: vendas por loja/dia/categoria]
        |
        v
[Consultas analíticas / benchmark]
```

As camadas Silver e Gold são gravadas duas vezes, uma em cada formato de
tabela (Delta Lake e Apache Iceberg), sobre o mesmo armazenamento de objetos
local (filesystem ou MinIO), para comparação justa.

## Decisões e justificativas (a preencher durante o TCC)

- **Formato de tabela:** Delta Lake vs Iceberg — objeto do estudo.
- **Motor de processamento:** Apache Spark, por suportar os dois formatos.
- **Armazenamento:** local/MinIO, para reproduzibilidade sem custo de nuvem.
- **Dados:** sintéticos, gerados com seed fixa, para qualquer pessoa reproduzir
  os experimentos.

## Limitações conhecidas

- Ambiente de nó único: resultados de desempenho são relativos (Delta vs
  Iceberg no mesmo hardware), não absolutos.
- Dados sintéticos não capturam toda a complexidade de um varejo real
  (devoluções, promoções, rupturas etc. podem ser adicionados como cenários).
