---
dataset:
  id: frentes-deputados
  fonte: camara
  titulo: "Membros das frentes parlamentares"
  resumo: "Uma linha por deputado membro de cada frente."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2003", fim: em-curso}
  unidade: "a participação de um deputado numa frente"
  granularidade: {espacial: "deputado (UF)", temporal: "legislatura"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 14}
  dados_pessoais:
    - {coluna: deputado_nome, categoria: "nome parlamentar do membro"}
    - {coluna: deputado_id, categoria: "código do deputado membro"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Membros das frentes parlamentares

## Resumo

Quem participa de cada frente parlamentar (arquivo de cerca de 98 MB). Junta-se a `frentes` por `id`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/frentes-deputados` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2003 a em-curso |
| Unidade (uma linha) | a participação de um deputado numa frente |
| Granularidade | espacial: deputado (UF); temporal: legislatura |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | — |
| Dados pessoais | `deputado_nome` (nome parlamentar do membro); `deputado_id` (código do deputado membro) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/frentesDeputados/csv/frentesDeputados.csv`.
- **No bruto:** `frentes-deputados@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- Arquivo único de 98 MB em 2026-12-09. A conferência de colunas e do lake usou os primeiros 6 MB (15.918 linhas); as contagens totais não foram medidas.
- `datainicio` e `datafim` vêm vazias nas linhas conferidas.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Código da frente parlamentar | inteiro como texto; junta com `frentes.id` | todo |
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `titulo` | `titulo` | texto | Título da frente | texto | todo |
| `deputado_id` | `deputado_.id` | texto | Código do deputado membro | inteiro como texto | todo |
| `deputado_uri` | `deputado_.uri` | texto | Endereço da API v2 do deputado | URL | todo |
| `deputado_uripartido` | `deputado_.uriPartido` | texto | Endereço do partido do deputado | URL | todo |
| `deputado_nome` | `deputado_.nome` | texto | Nome parlamentar do membro | texto | todo |
| `deputado_siglauf` | `deputado_.siglaUf` | texto | UF do membro | AC...TO | todo |
| `deputado_idlegislatura` | `deputado_.idLegislatura` | texto | Legislatura do membro | inteiro como texto | todo |
| `deputado_urlfoto` | `deputado_.urlFoto` | texto | Foto do membro | URL | todo |
| `deputado_codtitulo` | `deputado_.codTitulo` | texto | Código do título do membro na frente | inteiro como texto | todo |
| `deputado_titulo` | `deputado_.titulo` | texto | Título do membro na frente (Coordenador, Membro...) | texto | todo |
| `datainicio` | `dataInicio` | texto | Data de entrada do membro na frente | AAAA-MM-DD; vazia nas linhas conferidas | todo |
| `datafim` | `dataFim` | texto | Data de saída do membro | AAAA-MM-DD; vazia nas linhas conferidas | todo |
| `ano` | carimbo do nome do arquivo | inteiro | Ano da versão vigente do arquivo (`@AAAAMMDD`); é a partição | AAAA | todo |

## No lake

- Dataset `camara/frentes-deputados`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente. As colunas `deputado_.id`, `deputado_.uri`... da fonte (com ponto) viram `deputado_id`, `deputado_uri`...
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Nome de coluna com ponto na fonte** (`deputado_.id`); no lake o ponto some.
- **Dado pessoal publicado como está** (nome e código do deputado membro).
- Conferido em 2026-12-09 com o fetcher 0.1.0 em amostra de 6 MB (15.918 linhas, lake = bruto); o arquivo inteiro não foi baixado.

## Exemplos

```python
import polars as pl

fd = pl.scan_parquet(
    "lake/camara/frentes-deputados/**/*.parquet", hive_partitioning=True
)
fd.group_by("id", "titulo").agg(pl.col("deputado_id").n_unique().alias("membros")).sort(
    "membros", descending=True
).head(10).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
