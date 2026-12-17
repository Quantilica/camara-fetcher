---
dataset:
  id: votacoes-orientacoes
  fonte: camara
  titulo: "Orientações de bancada nas votações"
  resumo: "Uma linha por bancada, bloco ou governo e votação, com a orientação dada."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2003", fim: em-curso}
  unidade: "a orientação de uma bancada numa votação"
  granularidade: {espacial: "bancada ou bloco", temporal: "dia (da votação)"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 7}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Orientações de bancada nas votações

## Resumo

Como cada bancada orientou o voto em cada votação nominal do Plenário, desde 2003.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/votacoes-orientacoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2003 a em-curso |
| Unidade (uma linha) | a orientação de uma bancada numa votação |
| Granularidade | espacial: bancada ou bloco; temporal: dia (da votação) |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 7 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoesOrientacoes/csv/votacoesOrientacoes-<AAAA>.csv`.
- **No bruto:** `votacoes-orientacoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 2003) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 1.057 linhas, 64 votações e 23 siglas de bancada, todas do Plenário (`PLEN`).
- `orientacao` tem quatro valores em 2012: `Sim`, `Não`, `Obstrução` e `Liberado`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_votacao` | `idVotacao` | texto | Código da votação, no formato <proposição ou evento>-<sequência>. | — | — |
| `url_api_votacao` | `uriVotacao` | texto | Endereço da API de dados abertos da Câmara (v2) da votação. | — | — |
| `sigla_orgao` | `siglaOrgao` | texto | Sigla do órgão em que houve a votação. | — | — |
| `descricao_resultado` | `descricao` | texto | Descrição do resultado da votação. | — | — |
| `sigla_bancada` | `siglaBancada` | texto | Sigla da bancada (partido, bloco, governo, maioria, minoria etc.) que orientou o voto. | — | — |
| `url_api_bancada` | `uriBancada` | texto | Endereço da API da bancada, quando é um partido ou bloco cadastrado. | — | — |
| `orientacao` | `orientacao` | texto | Orientação da bancada: Sim, Não, Liberado, Obstrução etc. | — | — |

## No lake

- Dataset `camara/votacoes-orientacoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/votacoes-orientacoes.columns.toml`), com nomes descritivos em português.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`sigla_bancada` mistura partidos, blocos e governo** (`Bl UniPpFdrPsdbCid...`, `Fdr PT-PCdoB-PV`); a composição de cada bloco muda de ano a ano e não vem na tabela.
- `url_api_bancada` só existe quando a bancada é um partido (237 linhas vazias em 1.057 em 2012).
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (1.057 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (24 arquivos anuais, de 2003 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

ori = pl.scan_parquet(
    "lake/camara/votacoes-orientacoes/**/*.parquet", hive_partitioning=True
)
obstrucao = (
    ori.filter((pl.col("ano") == 2024) & (pl.col("orientacao") == "Obstrução"))
    .group_by("sigla_bancada")
    .agg(pl.len().alias("votacoes"))
    .sort("votacoes", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
