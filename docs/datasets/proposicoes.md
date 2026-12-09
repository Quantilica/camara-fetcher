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
  lake: {estado: convertido, particoes: [ano], chave: [id], colunas: 31}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Proposições legislativas da Câmara dos Deputados

## Resumo

Cadastro das proposições por ano de apresentação, desde 1934, com a identificação (tipo, número, ano), o resumo oficial (ementa), as relações com outras proposições e o último andamento. As demais tabelas (autores, temas, votações) juntam-se a ela por `id`.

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
| Chave | `id` |
| Colunas | 31 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/proposicoes/csv/proposicoes-<AAAA>.csv`.
- **No bruto:** `proposicoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1934) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Uma linha por proposição; `id` não repete no arquivo (23.510 linhas e 23.510 códigos em 2012).
- O arquivo de cada ano reúne as proposições apresentadas naquele ano. Em 2012 o `ano` da fonte vale `2012` ou `0` (proposições sem ano informado); em 2024, 33.489 linhas têm `ano` diferente do ano do arquivo.
- As colunas `ultimostatus_*` descrevem o andamento mais recente **no dia em que o arquivo foi gerado**, mesmo nos arquivos antigos: o arquivo de 2012, gerado em 2026-12-09, traz andamentos de até 2026-12-08.
- Colunas sempre vazias nos arquivos conferidos: `uripropanterior` e `urnfinal` (2012).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Código numérico da proposição na Câmara (identificador único no arquivo) | inteiro como texto | todo |
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `siglatipo` | `siglaTipo` | texto | Sigla do tipo da proposição | PL, PEC, REQ, MPV... (80 valores em 2012) | todo |
| `numero` | `numero` | texto | Número da proposição dentro do tipo e do ano | inteiro como texto | todo |
| `ano_dado` | `ano` | texto | Ano da proposição (o `ano` da fonte); no lake o nome muda porque `ano` é a partição (o ano do arquivo) | AAAA; `0` quando a fonte não informa | todo |
| `codtipo` | `codTipo` | texto | Código do tipo da proposição | inteiro (173 valores em 2012) | todo |
| `descricaotipo` | `descricaoTipo` | texto | Nome do tipo da proposição | texto | todo |
| `ementa` | `ementa` | texto | Resumo oficial do conteúdo da proposição | texto livre, pode ter quebra de linha | todo |
| `ementadetalhada` | `ementaDetalhada` | texto | Ementa detalhada, quando existe | texto livre | todo |
| `keywords` | `keywords` | texto | Palavras-chave da indexação | texto separado por vírgula | todo |
| `dataapresentacao` | `dataApresentacao` | texto | Data e hora de apresentação | AAAA-MM-DDThh:mm:ss, sem fuso | todo |
| `uriorgaonumerador` | `uriOrgaoNumerador` | texto | Endereço da API v2 do órgão que numerou a proposição | URL | todo |
| `uripropanterior` | `uriPropAnterior` | texto | Endereço da proposição anterior (a que esta substitui) | URL; vazio em todas as linhas dos arquivos conferidos | todo |
| `uripropprincipal` | `uriPropPrincipal` | texto | Endereço da proposição principal, quando esta é apensada | URL | todo |
| `uripropposterior` | `uriPropPosterior` | texto | Endereço da proposição posterior; pode apontar para a API do Senado | URL | todo |
| `urlinteiroteor` | `urlInteiroTeor` | texto | Endereço do inteiro teor | URL | todo |
| `urnfinal` | `urnFinal` | texto | URN final da proposição | texto; vazio em todas as linhas de 2012 | todo |
| `ultimostatus_datahora` | `ultimoStatus_dataHora` | texto | Data e hora do último andamento registrado | AAAA-MM-DDThh:mm:ss | todo |
| `ultimostatus_sequencia` | `ultimoStatus_sequencia` | texto | Sequência do último andamento no histórico da proposição | inteiro como texto | todo |
| `ultimostatus_urirelator` | `ultimoStatus_uriRelator` | texto | Endereço do deputado relator no último andamento | URL | todo |
| `ultimostatus_idorgao` | `ultimoStatus_idOrgao` | texto | Código do órgão em que a proposição estava no último andamento | inteiro como texto | todo |
| `ultimostatus_siglaorgao` | `ultimoStatus_siglaOrgao` | texto | Sigla do órgão do último andamento | texto | todo |
| `ultimostatus_uriorgao` | `ultimoStatus_uriOrgao` | texto | Endereço da API v2 do órgão do último andamento | URL | todo |
| `ultimostatus_regime` | `ultimoStatus_regime` | texto | Regime de tramitação | texto (12 valores em 2012) | todo |
| `ultimostatus_descricaotramitacao` | `ultimoStatus_descricaoTramitacao` | texto | Tipo de tramitação do último andamento | texto (68 valores em 2012) | todo |
| `ultimostatus_idtipotramitacao` | `ultimoStatus_idTipoTramitacao` | texto | Código do tipo de tramitação | inteiro como texto | todo |
| `ultimostatus_descricaosituacao` | `ultimoStatus_descricaoSituacao` | texto | Situação da proposição depois do último andamento | texto (23 valores em 2012) | todo |
| `ultimostatus_idsituacao` | `ultimoStatus_idSituacao` | texto | Código da situação | inteiro como texto | todo |
| `ultimostatus_despacho` | `ultimoStatus_despacho` | texto | Texto do despacho do último andamento | texto livre | todo |
| `ultimostatus_apreciacao` | `ultimoStatus_apreciacao` | texto | Forma de apreciação (conclusiva, plenário) | texto | todo |
| `ultimostatus_url` | `ultimoStatus_url` | texto | Endereço do documento do último andamento | URL | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/proposicoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- A coluna `ano` da fonte é o ano da proposição; no lake o nome `ano` é da partição (o ano do arquivo). Quando os dois diferem, o conversor do lake grava a coluna da fonte como `ano_dado` (a coluna segue inteira, só muda o nome).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`ultimostatus_*` não é histórico.** É o estado do dia da geração, repetido em cada arquivo anual. Para a história da tramitação use as tabelas de votações; esta fonte não publica os andamentos um a um nos arquivos (conferido em 2026-12-09).
- **`ano_dado` não é o ano do arquivo.** Para filtrar por ano de apresentação use `dataapresentacao`; `ano_dado` vale `0` em parte das linhas (2012).
- **Textos com quebra de linha.** `ementa`, `ementadetalhada` e `ultimostatus_despacho` têm quebras de linha entre aspas; leia com um leitor de CSV que as aceite (o conversor do lake lê com o leitor de uma thread do DuckDB por isso).
- **Relações por URL.** `uripropposterior` pode apontar para a API do Senado (`legis.senado.leg.br`), não só para a da Câmara.
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos arquivos 2012 (23.510 linhas, lake = bruto) e 2024 (53 MB).

## Exemplos

```python
import polars as pl

prop = pl.scan_parquet("lake/camara/proposicoes/**/*.parquet", hive_partitioning=True)
por_tipo = (
    prop.filter(pl.col("ano") == 2024)
    .group_by("siglatipo")
    .agg(pl.len().alias("proposicoes"))
    .sort("proposicoes", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
