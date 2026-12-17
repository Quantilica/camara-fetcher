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
    - {coluna: nome_deputado, categoria: "nome parlamentar do membro"}
    - {coluna: url_api_deputado, categoria: "endereço do cadastro do deputado"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Membros dos órgãos por legislatura

## Resumo

Composição dos órgãos, um arquivo por legislatura (`-L57`), da 51ª em diante. Junta-se a `orgaos` por `url_api_orgao`.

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
| Dados pessoais | `nome_deputado` (nome parlamentar do membro); `url_api_deputado` (endereço do cadastro do deputado) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/orgaosDeputados/csv/orgaosDeputados-L<N>.csv`.
- **No bruto:** `orgaos-deputados_L<N>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- Na 57ª legislatura: 13.428 linhas, 218 órgãos e 663 deputados em 2026-12-09.
- `sigla_partido` e `sigla_uf` vazios em 1.369 linhas (membros que não são deputados).
- A 58ª legislatura já existe na fonte (a eleição foi em 2026).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `url_api_orgao` | `uriOrgao` | texto | Endereço da API de dados abertos da Câmara (v2) do órgão. | — | — |
| `sigla_orgao` | `siglaOrgao` | texto | Sigla do órgão. | — | — |
| `nome_orgao` | `nomeOrgao` | texto | Nome completo do órgão. | — | — |
| `nome_publicacao_orgao` | `nomePublicacaoOrgao` | texto | Nome do órgão como é publicado nos documentos oficiais. | — | — |
| `url_api_deputado` | `uriDeputado` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado. | — | — |
| `nome_deputado` | `nomeDeputado` | texto | Nome parlamentar do deputado. | — | — |
| `sigla_partido` | `siglaPartido` | texto | Sigla do partido do membro; vazia para quem não é deputado. | — | — |
| `sigla_uf` | `siglaUF` | texto | Sigla da unidade da federação do deputado; vazia quando a fonte não a informa. | — | — |
| `cargo` | `cargo` | texto | Cargo do deputado no órgão (Titular, Suplente, Presidente, 1º Vice-Presidente etc.; 43 valores na 57ª legislatura). | — | — |
| `data_inicio` | `dataInicio` | data | Data de início da participação do deputado no órgão. | — | — |
| `data_fim` | `dataFim` | data | Data de fim da participação do deputado no órgão; vazia quando continua. | — | — |

## No lake

- Dataset `camara/orgaos-deputados`, particionado por `ano` e `legislatura`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/orgaos-deputados.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data_inicio`, `data_fim`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Partições `ano` (ano de início da legislatura: 2023 para a 57ª) e `legislatura` (o número do nome do arquivo).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`ano` é o início da legislatura**, não o ano do cargo; use `data_inicio` e `data_fim`.
- **Dado pessoal publicado como está** (nome do membro).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (57ª legislatura, 13.428 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (8 arquivos, das legislaturas 51 a 58): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

od = pl.scan_parquet(
    "lake/camara/orgaos-deputados/**/*.parquet", hive_partitioning=True
)
od.filter(pl.col("legislatura") == 57).group_by("cargo").len().sort(
    "len", descending=True
).head(10).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
