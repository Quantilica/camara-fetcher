---
dataset:
  id: votacoes-proposicoes
  fonte: camara
  titulo: "Proposições afetadas pelas votações"
  resumo: "Uma linha por proposição afetada por cada votação."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1984", fim: em-curso}
  unidade: "uma proposição afetada por uma votação"
  granularidade: {espacial: "nacional", temporal: "dia"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 12}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Proposições afetadas pelas votações

## Resumo

Proposições que a votação afetou (por exemplo, a que recebeu a emenda votada). Junta-se a `votacoes` por `idvotacao` = `id` e a `proposicoes` por `proposicao_id` = `id`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/votacoes-proposicoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1984 a em-curso |
| Unidade (uma linha) | uma proposição afetada por uma votação |
| Granularidade | espacial: nacional; temporal: dia |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 12 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoesProposicoes/csv/votacoesProposicoes-<AAAA>.csv`.
- **No bruto:** `votacoes-proposicoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1984) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 3.711 linhas, 3.673 votações e 2.276 proposições.
- `proposicao_ano` vai de 1990 a 2024 em 2012: a votação de um ano pode afetar proposições bem anteriores.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `idvotacao` | `idVotacao` | texto | Identificador da votação | texto; junta com `votacoes.id` | todo |
| `urivotacao` | `uriVotacao` | texto | Endereço da API v2 da votação | URL | todo |
| `data` | `data` | texto | Data da votação | AAAA-MM-DD | todo |
| `descricao` | `descricao` | texto | Descrição da votação | texto livre | todo |
| `proposicao_id` | `proposicao_id` | texto | Código da proposição afetada pela votação | inteiro como texto | todo |
| `proposicao_uri` | `proposicao_uri` | texto | Endereço da API v2 da proposição | URL | todo |
| `proposicao_titulo` | `proposicao_titulo` | texto | Título curto (`<tipo> <número>/<ano>`) | texto | todo |
| `proposicao_ementa` | `proposicao_ementa` | texto | Ementa da proposição | texto livre | todo |
| `proposicao_codtipo` | `proposicao_codTipo` | texto | Código do tipo da proposição | inteiro como texto | todo |
| `proposicao_siglatipo` | `proposicao_siglaTipo` | texto | Sigla do tipo da proposição | texto | todo |
| `proposicao_numero` | `proposicao_numero` | texto | Número da proposição | inteiro como texto | todo |
| `proposicao_ano` | `proposicao_ano` | texto | Ano da proposição | AAAA | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/votacoes-proposicoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Não confunda com `votacoes-objetos`** (o que foi votado); aqui está o que foi afetado.
- Nem toda votação aparece (3.673 das 5.434 de 2012).
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (3.711 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

vp = pl.scan_parquet(
    "lake/camara/votacoes-proposicoes/**/*.parquet", hive_partitioning=True
)
vp.filter(pl.col("ano") == 2024).select(
    "idvotacao", "proposicao_titulo", "proposicao_ementa"
).head(5).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
