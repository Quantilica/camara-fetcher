---
dataset:
  id: proposicoes-temas
  fonte: camara
  titulo: "Temas das proposições"
  resumo: "Uma linha por tema atribuído a cada proposição."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1945", fim: em-curso}
  unidade: "um tema de uma proposição"
  granularidade: {espacial: "nacional", temporal: "ano da proposição"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 6}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Temas das proposições

## Resumo

Classificação temática das proposições (30 temas em 2024). A tabela traz a identificação da proposição por tipo, número e endereço, sem o código numérico.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/proposicoes-temas` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1945 a em-curso |
| Unidade (uma linha) | um tema de uma proposição |
| Granularidade | espacial: nacional; temporal: ano da proposição |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 6 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoesTemas/csv/proposicoesTemas-<AAAA>.csv`.
- **No bruto:** `proposicoes-temas_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1945) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 5.496 linhas para 4.917 proposições. Uma proposição pode ter mais de um tema.
- A fonte não traz o `id` da proposição, só `uriproposicao` (`.../proposicoes/<id>`), tipo e número; o `id` está no fim do endereço.
- A coluna `ano` da fonte coincide com a partição `ano` em todas as linhas dos arquivos conferidos (2012 e 2024); por isso o conversor do lake a omite, e o ano está na partição. Se um arquivo trouxer `ano` diferente da partição, a coluna aparece como `ano_dado`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `uriproposicao` | `uriProposicao` | texto | Endereço da API v2 da proposição | URL | todo |
| `siglatipo` | `siglaTipo` | texto | Sigla do tipo da proposição | texto | todo |
| `numero` | `numero` | texto | Número da proposição | inteiro como texto | todo |
| `codtema` | `codTema` | texto | Código do tema | inteiro como texto (30 temas em 2024) | todo |
| `tema` | `tema` | texto | Nome do tema da proposição | texto | todo |
| `relevancia` | `relevancia` | texto | Relevância do tema para a proposição | inteiro como texto; só `0` nos arquivos conferidos | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/proposicoes-temas`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- A coluna `ano` da fonte não aparece como coluna quando é igual à partição (nenhuma informação se perde: o valor está em `ano=`).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Junção por endereço.** Para juntar com `proposicoes`, extraia o `id` do fim de `uriproposicao` (`regexp_extract`), ou junte por tipo, número e ano.
- `relevancia` vale `0` em todas as linhas conferidas (2012 e 2024).
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos arquivos 2012 (5.496 linhas) e 2024.

## Exemplos

```python
import polars as pl

temas = pl.scan_parquet(
    "lake/camara/proposicoes-temas/**/*.parquet", hive_partitioning=True
)
por_tema = (
    temas.filter(pl.col("ano") == 2024)
    .group_by("tema")
    .agg(pl.col("uriproposicao").n_unique().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
