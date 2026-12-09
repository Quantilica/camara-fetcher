---
dataset:
  id: proposicoes-autores
  fonte: camara
  titulo: "Autores das proposições"
  resumo: "Uma linha por autor de cada proposição, com o tipo de autor, o partido e a UF quando é deputado."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1934", fim: em-curso}
  unidade: "um autor de uma proposição"
  granularidade: {espacial: "nacional", temporal: "dia (por ano da proposição)"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 12}
  dados_pessoais:
    - {coluna: nomeautor, categoria: "nome do autor (parlamentar ou entidade)"}
    - {coluna: iddeputadoautor, categoria: "código do deputado autor"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Autores das proposições

## Resumo

Quem assinou cada proposição: deputados, bancadas, órgãos da Câmara e do Senado, Poder Executivo e outros autores. Junta-se a `proposicoes` por `idproposicao`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/proposicoes-autores` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1934 a em-curso |
| Unidade (uma linha) | um autor de uma proposição |
| Granularidade | espacial: nacional; temporal: dia (por ano da proposição) |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 12 |
| Unidades de medida | — |
| Dados pessoais | `nomeautor` (nome do autor (parlamentar ou entidade)); `iddeputadoautor` (código do deputado autor) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoesAutores/csv/proposicoesAutores-<AAAA>.csv`.
- **No bruto:** `proposicoes-autores_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1934) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 27.941 linhas para 23.514 proposições (uma proposição pode ter vários autores; `ordemassinatura` ordena e `proponente` marca o primeiro).
- Vinte tipos de autor em 2012, de `Deputado(a)` a `Órgão do Senado Federal`. Quando o autor não é deputado, `iddeputadoautor` fica vazio (4.159 linhas em 2012) e `uriautor` aponta para outro recurso (órgão, por exemplo).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `idproposicao` | `idProposicao` | texto | Código da proposição | inteiro como texto; junta com `proposicoes.id` | todo |
| `uriproposicao` | `uriProposicao` | texto | Endereço da API v2 da proposição | URL | todo |
| `iddeputadoautor` | `idDeputadoAutor` | texto | Código do deputado autor; vazio quando o autor não é deputado | inteiro como texto | todo |
| `uriautor` | `uriAutor` | texto | Endereço do autor (deputado, órgão ou outro) | URL | todo |
| `codtipoautor` | `codTipoAutor` | texto | Código do tipo de autor | inteiro (20 valores em 2012) | todo |
| `tipoautor` | `tipoAutor` | texto | Tipo de autor: deputado, bancada, órgão do Senado, Poder Executivo... | texto | todo |
| `nomeautor` | `nomeAutor` | texto | Nome do autor como a Câmara o registra (parlamentar ou entidade) | texto | todo |
| `siglapartidoautor` | `siglaPartidoAutor` | texto | Partido do autor deputado | texto | todo |
| `uripartidoautor` | `uriPartidoAutor` | texto | Endereço do partido do autor | URL | todo |
| `siglaufautor` | `siglaUFAutor` | texto | UF do autor deputado | AC...TO | todo |
| `ordemassinatura` | `ordemAssinatura` | texto | Posição do autor na lista de assinaturas | inteiro como texto, 1 a 99 | todo |
| `proponente` | `proponente` | texto | `1` se é o proponente (primeiro autor), `0` se apoiador | 0, 1 | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/proposicoes-autores`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Não é uma linha por proposição.** Junte com `proposicoes` por `idproposicao` = `id` e agrupe antes de contar proposições.
- **Autor que não é deputado** vem sem partido nem UF (3.442 linhas sem partido em 2012); `nomeautor` traz o texto que a Câmara registra, como `Senado Federal - <nome>`.
- O `ano` das proposições vem do arquivo (partição `ano`), não de uma coluna.
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (27.941 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

aut = pl.scan_parquet(
    "lake/camara/proposicoes-autores/**/*.parquet", hive_partitioning=True
)
mais_ativos = (
    aut.filter((pl.col("ano") == 2024) & (pl.col("proponente") == "1"))
    .filter(pl.col("iddeputadoautor").is_not_null())
    .group_by("nomeautor")
    .agg(pl.col("idproposicao").n_unique().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .head(10)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
