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
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 7}
  unidades_de_medida:
    numero_proposicao: "número"
    ano_proposicao: "ano"
    relevancia: "grau, de 0 a 3"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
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
| Colunas | 7 |
| Unidades de medida | `numero_proposicao`: número; `ano_proposicao`: ano; `relevancia`: grau, de 0 a 3 |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoesTemas/csv/proposicoesTemas-<AAAA>.csv`.
- **No bruto:** `proposicoes-temas_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1945) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 5.496 linhas para 4.917 proposições. Uma proposição pode ter mais de um tema.
- A fonte não traz o código da proposição (`codigo_proposicao`), só `url_api_proposicao` (`.../proposicoes/<id>`), tipo e número; o código está no fim do endereço.
- A coluna `ano` da fonte (o ano da proposição) coincide com a partição `ano` em todas as linhas dos arquivos conferidos (2012 e 2024) e é gravada como `ano_proposicao`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `url_api_proposicao` | `uriProposicao` | texto | Endereço da API de dados abertos da Câmara (v2) da proposição. | — | — |
| `sigla_tipo` | `siglaTipo` | texto | Sigla do tipo de proposição. | — | — |
| `numero_proposicao` | `numero` | inteiro | Número da proposição dentro do tipo e do ano. | número | — |
| `ano_proposicao` | `ano` | inteiro | Ano da proposição. | ano | — |
| `codigo_tema` | `codTema` | texto | Código do tema na tabela da Câmara. | — | — |
| `nome_tema` | `tema` | texto | Nome do tema da proposição. | — | — |
| `relevancia` | `relevancia` | inteiro | Grau de relevância do tema para a proposição, de 0 a 3; vale 0 em quase todas as linhas. | grau, de 0 a 3 | — |

## No lake

- Dataset `camara/proposicoes-temas`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/proposicoes-temas.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: inteiros (`int32`): `numero_proposicao`, `ano_proposicao`, `relevancia`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- A coluna `ano` da fonte é gravada como `ano_proposicao`, porque o nome `ano` é da partição.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Junção por endereço.** Para juntar com `proposicoes`, extraia o código do fim de `url_api_proposicao` (`regexp_extract`) e junte com `codigo_proposicao`, ou junte por `sigla_tipo`, `numero_proposicao` e `ano_proposicao`.
- `relevancia` vale `0` em todas as linhas de 2012; em 2024 vai de 0 a 3, mas 23.751 das 23.771 linhas valem 0 (conferido em 2026-12-17).
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos arquivos 2012 (5.496 linhas) e 2024.
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (81 arquivos anuais, de 1946 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

temas = pl.scan_parquet(
    "lake/camara/proposicoes-temas/**/*.parquet", hive_partitioning=True
)
por_tema = (
    temas.filter(pl.col("ano") == 2024)
    .group_by("nome_tema")
    .agg(pl.col("url_api_proposicao").n_unique().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
