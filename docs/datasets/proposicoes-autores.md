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
  unidades_de_medida:
    ordem_assinatura: "ordem"
  dados_pessoais:
    - {coluna: nome_autor, categoria: "nome do autor (parlamentar ou entidade)"}
    - {coluna: codigo_deputado_autor, categoria: "código do deputado autor"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Autores das proposições

## Resumo

Quem assinou cada proposição: deputados, bancadas, órgãos da Câmara e do Senado, Poder Executivo e outros autores. Junta-se a `proposicoes` por `codigo_proposicao`.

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
| Unidades de medida | `ordem_assinatura`: ordem |
| Dados pessoais | `nome_autor` (nome do autor (parlamentar ou entidade)); `codigo_deputado_autor` (código do deputado autor) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoesAutores/csv/proposicoesAutores-<AAAA>.csv`.
- **No bruto:** `proposicoes-autores_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1934) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 27.941 linhas para 23.514 proposições (uma proposição pode ter vários autores; `ordem_assinatura` ordena e `e_proponente` marca o primeiro).
- Vinte tipos de autor em 2012, de `Deputado(a)` a `Órgão do Senado Federal`. Quando o autor não é deputado, `codigo_deputado_autor` fica vazio (4.159 linhas em 2012) e `url_api_autor` aponta para outro recurso (órgão, por exemplo).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_proposicao` | `idProposicao` | texto | Código da proposição na API da Câmara; se repete uma vez por autor. | — | — |
| `url_api_proposicao` | `uriProposicao` | texto | Endereço da API de dados abertos da Câmara (v2) da proposição. | — | — |
| `codigo_deputado_autor` | `idDeputadoAutor` | texto | Código na API da Câmara do deputado autor; vazio quando o autor não é deputado. | — | — |
| `url_api_autor` | `uriAutor` | texto | Endereço da API do autor (deputado, órgão ou outra entidade). | — | — |
| `codigo_tipo_autor` | `codTipoAutor` | texto | Código do tipo de autor. | — | — |
| `descricao_tipo_autor` | `tipoAutor` | texto | Descrição do tipo de autor (Deputado(a), Senador(a), Órgão do Poder Executivo etc.). | — | — |
| `nome_autor` | `nomeAutor` | texto | Nome do autor. | — | — |
| `sigla_partido_autor` | `siglaPartidoAutor` | texto | Sigla do partido do autor, quando é parlamentar. | — | — |
| `url_api_partido_autor` | `uriPartidoAutor` | texto | Endereço da API do partido do autor. | — | — |
| `sigla_uf` | `siglaUFAutor` | texto | Sigla da unidade da federação do autor, quando é parlamentar. | — | — |
| `ordem_assinatura` | `ordemAssinatura` | inteiro | Posição do autor na ordem de assinatura da proposição. | ordem | — |
| `e_proponente` | `proponente` | lógico | Verdadeiro quando o autor é o proponente (primeiro signatário) da proposição. | — | — |

## No lake

- Dataset `camara/proposicoes-autores`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/proposicoes-autores.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: inteiros (`int32`): `ordem_assinatura`; indicadores lógicos (`bool`): `e_proponente`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Não é uma linha por proposição.** Junte com `proposicoes` por `codigo_proposicao` e agrupe antes de contar proposições.
- **Autor que não é deputado** vem sem partido nem UF (3.442 linhas sem partido em 2012); `nome_autor` traz o texto que a Câmara registra, como `Senado Federal - <nome>`.
- O `ano` das proposições vem do arquivo (partição `ano`), não de uma coluna.
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (27.941 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (19 arquivos anuais, de 1935 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

aut = pl.scan_parquet(
    "lake/camara/proposicoes-autores/**/*.parquet", hive_partitioning=True
)
mais_ativos = (
    aut.filter((pl.col("ano") == 2024) & pl.col("e_proponente"))
    .filter(pl.col("codigo_deputado_autor").is_not_null())
    .group_by("nome_autor")
    .agg(pl.col("codigo_proposicao").n_unique().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .head(10)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
