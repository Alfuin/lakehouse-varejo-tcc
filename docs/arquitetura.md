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

## Ideia a considerar: Vercel e Supabase como camadas complementares

Registrado em 28/12/2026 como possibilidade a avaliar, sem compromisso de uso.
A regra de desenho: essas plataformas **não** entram no núcleo do lakehouse,
para não enfraquecer a proposta de arquitetura aberta e reproduzível.

- **Vercel (apresentação):** dashboard web com os resultados dos benchmarks
  (gráficos Delta vs Iceberg, tempos, tamanhos de arquivo). Diferencial para a
  apresentação à banca, sem interferir no experimento.
- **Supabase (resultados):** Postgres gerenciado para guardar as métricas de
  cada execução do benchmark; o dashboard lê daí.
- **Supabase como catálogo do Iceberg (avaliar com cautela):** o Iceberg aceita
  catálogo JDBC em Postgres, então seria tecnicamente possível. Porém adiciona
  dependência externa e latência a um experimento que deve ser reproduzível
  offline — risco de a banca questionar se a arquitetura para sem o serviço.
  Tendência: não usar como peça central.
- **Núcleo permanece aberto e local:** Spark, Delta Lake, Iceberg e
  armazenamento (filesystem/MinIO) rodando com Docker, sem fornecedor.

Síntese da ideia: núcleo aberto e local + Supabase só para resultados +
Vercel só para o dashboard.

## Limitações conhecidas

- Ambiente de nó único: resultados de desempenho são relativos (Delta vs
  Iceberg no mesmo hardware), não absolutos.
- Dados sintéticos não capturam toda a complexidade de um varejo real
  (devoluções, promoções, rupturas etc. podem ser adicionados como cenários).
