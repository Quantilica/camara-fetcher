---
dataset:
  id: orgaos-deputados
  fonte: camara
  titulo: "Membros dos órgãos por legislatura"
  resumo: "Uma linha por deputado e órgão em cada legislatura, com o cargo e as datas de exercício."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1999", fim: em-curso}
  unidade: "a participação de um deputado num órgão"
  granularidade: {espacial: "deputado (partido e UF)", temporal: "legislatura"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano, legislatura], chave: [], colunas: 11}
  dados_pessoais:
    - {coluna: nomedeputado, categoria: "nome parlamentar do membro"}
    - {coluna: urideputado, categoria: "endereço do cadastro do deputado"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Membros dos órgãos por legislatura

## Resumo

Composição dos órgãos, um arquivo por legislatura (`-L57`), da 51ª em diante. Junta-se a `orgaos` por `uriorgao`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/orgaos-deputados` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1999 a em-curso |
| Unidade (uma linha) | a participação de um deputado num órgão |
| Granularidade | espacial: deputado (partido e UF); temporal: legislatura |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano`, `legislatura` |
| Chave | — |
| Colunas | 11 |
| Unidades de medida | — |
| Dados pessoais | `nomedeputado` (nome parlamentar do membro); `urideputado` (endereço do cadastro do deputado) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/orgaosDeputados/csv/orgaosDeputados-L<N>.csv`.
- **No bruto:** `orgaos-deputados_L<N>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- Na 57ª legislatura: 13.428 linhas, 218 órgãos e 663 deputados em 2026-12-09.
- `siglapartido` e `siglauf` vazios em 1.369 linhas (membros que não são deputados).
- A 58ª legislatura já existe na fonte (a eleição foi em 2026).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `uriorgao` | `uriOrgao` | texto | Endereço da API v2 do órgão | URL | todo |
| `siglaorgao` | `siglaOrgao` | texto | Sigla do órgão | texto | todo |
| `nomeorgao` | `nomeOrgao` | texto | Nome do órgão | texto | todo |
| `nomepublicacaoorgao` | `nomePublicacaoOrgao` | texto | Nome para publicação do órgão | texto | todo |
| `urideputado` | `uriDeputado` | texto | Endereço da API v2 do deputado | URL | todo |
| `nomedeputado` | `nomeDeputado` | texto | Nome parlamentar do membro | texto | todo |
| `siglapartido` | `siglaPartido` | texto | Partido do membro; vazio para quem não é deputado | texto | todo |
| `siglauf` | `siglaUF` | texto | UF do membro | AC...TO | todo |
| `cargo` | `cargo` | texto | Cargo no órgão (Titular, Suplente, Presidente...) | texto (43 valores na 57ª) | todo |
| `datainicio` | `dataInicio` | texto | Início do exercício no órgão | AAAA-MM-DD | todo |
| `datafim` | `dataFim` | texto | Fim do exercício no órgão; vazia enquanto vigente | AAAA-MM-DD | todo |
| `ano` | nome do arquivo | inteiro | Ano de início da legislatura do arquivo (2023 para a 57ª); é a partição | AAAA | todo |
| `legislatura` | nome do arquivo (`-L57`) | texto | Número da legislatura; é a partição | inteiro como texto | todo |

## No lake

- Dataset `camara/orgaos-deputados`, particionado por `ano` e `legislatura`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Partições `ano` (ano de início da legislatura: 2023 para a 57ª) e `legislatura` (o número do nome do arquivo).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`ano` é o início da legislatura**, não o ano do cargo; use `datainicio` e `datafim`.
- **Dado pessoal publicado como está** (nome do membro).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (57ª legislatura, 13.428 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

od = pl.scan_parquet(
    "lake/camara/orgaos-deputados/**/*.parquet", hive_partitioning=True
)
od.filter(pl.col("legislatura") == "57").group_by("cargo").len().sort(
    "len", descending=True
).head(10).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
