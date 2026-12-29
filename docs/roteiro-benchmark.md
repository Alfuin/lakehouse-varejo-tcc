# Roteiro de benchmark — Delta Lake vs Apache Iceberg

Protocolo planejado para os experimentos do TCC. Cada cenário roda nos dois
formatos, com os mesmos dados (seed fixa), mesmo hardware e mesmas consultas.
Registrar sempre: tempo de execução, arquivos gerados, tamanho em disco e
versões exatas de Spark/Delta/Iceberg.

## Cenários

1. **Ingestão inicial** — carga completa do CSV sintético para a camada Silver.
2. **Consulta analítica** — vendas por loja e mês; top produtos por categoria;
   filtro seletivo por data (partition pruning / data skipping).
3. **Upsert (MERGE)** — atualizar uma fração das linhas (ex.: correção de preço).
4. **Evolução de schema** — adicionar coluna e renomear coluna.
5. **Time travel** — consultar a versão anterior após um upsert.
6. **Manutenção** — compactação de arquivos pequenos (OPTIMIZE / rewrite) e
   limpeza de snapshots antigos (VACUUM / expire snapshots).
7. **Escrita incremental** — appends diários simulados por 30 dias.

## Métricas

- Tempo de parede por operação (mediana de N repetições, com warm-up).
- Número e tamanho dos arquivos de dados e metadados.
- Facilidade operacional (observações qualitativas: comandos, erros, docs).

## Cuidados de validade

- Mesma seed e mesmo volume de dados nos dois formatos.
- Limpar caches entre repetições quando o objetivo for leitura "fria".
- Anotar configurações do Spark (memória, paralelismo) junto aos resultados.
- Publicar scripts e dados gerados para reprodução.
