---
dataset:
  id: orgaos
  fonte: camara
  titulo: "Órgãos da Câmara (comissões, plenário, CPIs)"
  resumo: "Uma linha por órgão, com sigla, nome, tipo, datas e situação."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1999", fim: em-curso}
  unidade: "um órgão"
  granularidade: {espacial: "Câmara dos Deputados e Congresso Nacional", temporal: "data de início"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [url_api], colunas: 16}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Órgãos da Câmara (comissões, plenário, CPIs)

## Resumo

Cadastro dos órgãos da Câmara (3.895 em 2026-12-09): comissões permanentes e temporárias, Plenário, CPIs, conselhos. Arquivo único.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/orgaos` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1999 a em-curso |
| Unidade (uma linha) | um órgão |
| Granularidade | espacial: Câmara dos Deputados e Congresso Nacional; temporal: data de início |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `url_api` |
| Colunas | 16 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/orgaos/csv/orgaos.csv`.
- **No bruto:** `orgaos@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 3.895 linhas e 3.895 `url_api` distintos em 2026-12-09; 21 tipos de órgão.
- `data_hora_fim_original` e `url_website` vazias em todas as linhas; `codigo_situacao` vazio em 2.112.
- O código do órgão (`id`) não é coluna: está no fim de `url_api` (`.../orgaos/<id>`).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) do órgão; o final do endereço é o código do órgão. | — | — |
| `sigla_orgao` | `sigla` | texto | Sigla do órgão (comissão, plenário, mesa etc.). | — | — |
| `apelido_orgao` | `apelido` | texto | Apelido ou nome curto do órgão. | — | — |
| `nome_orgao` | `nome` | texto | Nome completo do órgão. | — | — |
| `nome_publicacao_orgao` | `nomePublicacao` | texto | Nome do órgão como é publicado nos documentos oficiais. | — | — |
| `codigo_tipo_orgao` | `codTipoOrgao` | texto | Código do tipo de órgão na tabela da Câmara (21 tipos). | — | — |
| `descricao_tipo_orgao` | `tipoOrgao` | texto | Descrição do tipo de órgão: comissão permanente, comissão especial, comissão parlamentar de inquérito, plenário etc. | — | — |
| `data_hora_inicio` | `dataInicio` | data e hora | Data de início do órgão; a fonte publica a hora, sempre 00:00:00, sem fuso (é um dia de calendário). | — | — |
| `data_hora_instalacao` | `dataInstalacao` | data e hora | Data de instalação do órgão; a fonte publica a hora, sempre 00:00:00, sem fuso (é um dia de calendário). | — | — |
| `data_hora_fim` | `dataFim` | data e hora | Data de fim do órgão; a fonte publica a hora, sempre 00:00:00, sem fuso (é um dia de calendário). | — | — |
| `data_hora_fim_original` | `dataFimOriginal` | data e hora | Data de fim originalmente prevista para o órgão; a fonte publica a hora, sempre 00:00:00, sem fuso; vazia em todos os registros observados. | — | — |
| `codigo_situacao` | `codSituacao` | texto | Código da situação do órgão (1 a 9); vazio em parte das linhas. | — | — |
| `descricao_situacao` | `descricaoSituacao` | texto | Descrição da situação do órgão (por exemplo Extinta, Instalada). | — | — |
| `nome_casa` | `casa` | texto | Casa legislativa do órgão (Câmara dos Deputados ou Congresso Nacional). | — | — |
| `sala` | `sala` | texto | Local (sala) onde o órgão se reúne, texto livre. | — | — |
| `url_website` | `urlWebsite` | texto | Endereço do site do órgão; vazio em todos os registros observados. | — | — |

## No lake

- Dataset `camara/orgaos`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/orgaos.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_inicio`, `data_hora_instalacao`, `data_hora_fim`, `data_hora_fim_original`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`sigla_orgao` não é única** (3.118 siglas para 3.895 órgãos); junte por `url_api`.
- **Datas com hora zerada.** `data_hora_inicio`, `data_hora_instalacao`, `data_hora_fim` e `data_hora_fim_original` são instantes (`timestamp`, sem fuso) porque a fonte publica `2020-03-20T00:00:00`, com a hora sempre `00:00:00` (é um dia de calendário). O conversor não tem um formato de data que aceite a hora zerada; para obter a data, converta (`.dt.date()` no Polars, `::date` no DuckDB).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (3.895 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

org = pl.read_parquet("lake/camara/orgaos/**/*.parquet", hive_partitioning=True)
org.group_by("descricao_tipo_orgao").len().sort("len", descending=True).head(10)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
