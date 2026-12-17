---
dataset:
  id: proposicoes
  fonte: camara
  titulo: "Proposições legislativas da Câmara dos Deputados"
  resumo: "Uma linha por proposição (projetos, emendas, requerimentos, medidas provisórias...) apresentada ou em tramitação, com ementa, datas e o último andamento."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1934", fim: em-curso}
  unidade: "uma proposição"
  granularidade: {espacial: "nacional (Câmara dos Deputados)", temporal: "dia (data de apresentação)"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [codigo_proposicao], colunas: 31}
  unidades_de_medida:
    numero_proposicao: "número"
    ano_proposicao: "ano"
    sequencia_ultimo_status: "ordem"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Proposições legislativas da Câmara dos Deputados

## Resumo

Cadastro das proposições por ano de apresentação, desde 1934, com a identificação (tipo, número, ano), o resumo oficial (ementa), as relações com outras proposições e o último andamento. As demais tabelas (autores, temas, votações) juntam-se a ela por `codigo_proposicao`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/proposicoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1934 a em-curso |
| Unidade (uma linha) | uma proposição |
| Granularidade | espacial: nacional (Câmara dos Deputados); temporal: dia (data de apresentação) |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `codigo_proposicao` |
| Colunas | 31 |
| Unidades de medida | `numero_proposicao`: número; `ano_proposicao`: ano; `sequencia_ultimo_status`: ordem |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoes/csv/proposicoes-<AAAA>.csv`.
- **No bruto:** `proposicoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1934) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Uma linha por proposição; `codigo_proposicao` não repete no arquivo (23.510 linhas e 23.510 códigos em 2012).
- O arquivo de cada ano reúne as proposições apresentadas naquele ano. Em 2012 o `ano` da fonte vale `2012` ou `0` (proposições sem ano informado); em 2024, 33.489 linhas têm `ano` diferente do ano do arquivo.
- As colunas `ultimostatus_*` descrevem o andamento mais recente **no dia em que o arquivo foi gerado**, mesmo nos arquivos antigos: o arquivo de 2012, gerado em 2026-12-09, traz andamentos de até 2026-12-08.
- Colunas sempre vazias nos arquivos conferidos: `url_api_proposicao_anterior` e `urn_final` (2012).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_proposicao` | `id` | texto | Código da proposição na API da Câmara. | — | — |
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) da proposição. | — | — |
| `sigla_tipo` | `siglaTipo` | texto | Sigla do tipo de proposição (PL, PEC, REQ, EMC etc.). | — | — |
| `numero_proposicao` | `numero` | inteiro | Número da proposição dentro do tipo e do ano. | número | — |
| `ano_proposicao` | `ano` | inteiro | Ano da proposição (0 em algumas proposições sem ano). | ano | — |
| `codigo_tipo` | `codTipo` | texto | Código do tipo de proposição na tabela da Câmara. | — | — |
| `descricao_tipo` | `descricaoTipo` | texto | Descrição do tipo de proposição. | — | — |
| `ementa` | `ementa` | texto | Ementa (resumo oficial) da proposição. | — | — |
| `ementa_detalhada` | `ementaDetalhada` | texto | Ementa detalhada da proposição, quando existe. | — | — |
| `palavras_chave` | `keywords` | texto | Palavras-chave da proposição, em texto. | — | — |
| `data_hora_apresentacao` | `dataApresentacao` | data e hora | Data e hora de apresentação da proposição, no horário de Brasília da fonte, sem conversão. | — | — |
| `url_api_orgao_numerador` | `uriOrgaoNumerador` | texto | Endereço da API do órgão que numerou a proposição. | — | — |
| `url_api_proposicao_anterior` | `uriPropAnterior` | texto | Endereço da API da proposição anterior (vazio em todos os registros observados). | — | — |
| `url_api_proposicao_principal` | `uriPropPrincipal` | texto | Endereço da API da proposição principal, quando esta é acessória. | — | — |
| `url_api_proposicao_posterior` | `uriPropPosterior` | texto | Endereço da proposição posterior, que pode ser do Senado. | — | — |
| `url_inteiro_teor` | `urlInteiroTeor` | texto | Endereço do texto integral da proposição no site da Câmara. | — | — |
| `urn_final` | `urnFinal` | texto | Identificador LexML (URN) da norma resultante (vazio em todos os registros observados). | — | — |
| `data_hora_ultimo_status` | `ultimoStatus_dataHora` | data e hora | Data e hora do último andamento (tramitação) da proposição, no horário de Brasília da fonte, sem conversão. | — | — |
| `sequencia_ultimo_status` | `ultimoStatus_sequencia` | inteiro | Número de ordem do último andamento na tramitação da proposição. | ordem | — |
| `url_api_relator_ultimo_status` | `ultimoStatus_uriRelator` | texto | Endereço da API do relator indicado no último andamento. | — | — |
| `codigo_orgao_ultimo_status` | `ultimoStatus_idOrgao` | texto | Código do órgão onde ocorreu o último andamento. | — | — |
| `sigla_orgao_ultimo_status` | `ultimoStatus_siglaOrgao` | texto | Sigla do órgão onde ocorreu o último andamento. | — | — |
| `url_api_orgao_ultimo_status` | `ultimoStatus_uriOrgao` | texto | Endereço da API do órgão onde ocorreu o último andamento. | — | — |
| `regime_ultimo_status` | `ultimoStatus_regime` | texto | Regime de tramitação (ordinário, prioridade, urgência etc.) no último andamento. | — | — |
| `descricao_tramitacao_ultimo_status` | `ultimoStatus_descricaoTramitacao` | texto | Descrição do tipo de tramitação do último andamento. | — | — |
| `codigo_tipo_tramitacao_ultimo_status` | `ultimoStatus_idTipoTramitacao` | texto | Código do tipo de tramitação do último andamento. | — | — |
| `descricao_situacao_ultimo_status` | `ultimoStatus_descricaoSituacao` | texto | Descrição da situação da proposição no último andamento. | — | — |
| `codigo_situacao_ultimo_status` | `ultimoStatus_idSituacao` | texto | Código da situação da proposição no último andamento. | — | — |
| `despacho_ultimo_status` | `ultimoStatus_despacho` | texto | Texto do despacho do último andamento (pode ser longo e ter quebras de linha). | — | — |
| `apreciacao_ultimo_status` | `ultimoStatus_apreciacao` | texto | Forma de apreciação da proposição (conclusiva ou do Plenário) no último andamento. | — | — |
| `url_ultimo_status` | `ultimoStatus_url` | texto | Endereço do documento do último andamento no site da Câmara. | — | — |

## No lake

- Dataset `camara/proposicoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/proposicoes.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_apresentacao`, `data_hora_ultimo_status`; inteiros (`int32`): `numero_proposicao`, `ano_proposicao`, `sequencia_ultimo_status`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- A coluna `ano` da fonte é o ano da proposição e chama-se `ano_proposicao` no lake, porque o nome `ano` é da partição (o ano do arquivo). Os dois diferem em muitas linhas (em 2024, 33.489).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`ultimostatus_*` não é histórico.** É o estado do dia da geração, repetido em cada arquivo anual. Para a história da tramitação use as tabelas de votações; esta fonte não publica os andamentos um a um nos arquivos (conferido em 2026-12-09).
- **`ano_proposicao` não é o ano do arquivo.** Para filtrar por ano de apresentação use `data_hora_apresentacao`; `ano_proposicao` vale `0` em parte das linhas (2012). Antes do lake tipado esta coluna chamava-se `ano_dado`.
- **Textos com quebra de linha.** `ementa`, `ementa_detalhada` e `despacho_ultimo_status` têm quebras de linha entre aspas; leia com um leitor de CSV que as aceite (o conversor do lake lê com o leitor de uma thread do DuckDB por isso).
- **Relações por URL.** `url_api_proposicao_posterior` pode apontar para a API do Senado (`legis.senado.leg.br`), não só para a da Câmara.
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos arquivos 2012 (23.510 linhas, lake = bruto) e 2024 (53 MB).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (19 arquivos anuais, de 1935 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

prop = pl.scan_parquet("lake/camara/proposicoes/**/*.parquet", hive_partitioning=True)
por_tipo = (
    prop.filter(pl.col("ano") == 2024)
    .group_by("sigla_tipo")
    .agg(pl.len().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
