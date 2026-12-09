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
  lake: {estado: convertido, particoes: [ano], chave: [uri], colunas: 16}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-09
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
| Chave | `uri` |
| Colunas | 16 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/orgaos/csv/orgaos.csv`.
- **No bruto:** `orgaos@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 3.895 linhas e 3.895 `uri` distintos em 2026-12-09; 21 tipos de órgão.
- `datafimoriginal` e `urlwebsite` vazias em todas as linhas; `codsituacao` vazio em 2.112.
- O código do órgão (`id`) não é coluna: está no fim de `uri` (`.../orgaos/<id>`).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `sigla` | `sigla` | texto | Sigla do órgão | texto | todo |
| `apelido` | `apelido` | texto | Nome curto do órgão | texto | todo |
| `nome` | `nome` | texto | Nome oficial do órgão | texto | todo |
| `nomepublicacao` | `nomePublicacao` | texto | Nome para publicação | texto | todo |
| `codtipoorgao` | `codTipoOrgao` | texto | Código do tipo de órgão | inteiro como texto (21 tipos) | todo |
| `tipoorgao` | `tipoOrgao` | texto | Tipo de órgão: comissão permanente, especial, CPI, plenário... | texto | todo |
| `datainicio` | `dataInicio` | texto | Data de início do órgão | AAAA-MM-DDThh:mm:ss | todo |
| `datainstalacao` | `dataInstalacao` | texto | Data de instalação | AAAA-MM-DDThh:mm:ss | todo |
| `datafim` | `dataFim` | texto | Data de fim | AAAA-MM-DDThh:mm:ss | todo |
| `datafimoriginal` | `dataFimOriginal` | texto | Data de fim original, antes de prorrogação | AAAA-MM-DDThh:mm:ss; vazia em todas as linhas de 2026-12-09 | todo |
| `codsituacao` | `codSituacao` | texto | Código da situação do órgão | 1 a 9 | todo |
| `descricaosituacao` | `descricaoSituacao` | texto | Situação do órgão | Criada, Instalada, Extinta, Constituída... (8 valores) | todo |
| `casa` | `casa` | texto | Casa legislativa do órgão | Câmara dos Deputados, Congresso Nacional | todo |
| `sala` | `sala` | texto | Sala onde o órgão funciona | texto livre | todo |
| `urlwebsite` | `urlWebsite` | texto | Site do órgão | URL; vazio em todas as linhas de 2026-12-09 | todo |
| `ano` | carimbo do nome do arquivo | inteiro | Ano da versão vigente do arquivo (`@AAAAMMDD`); é a partição | AAAA | todo |

## No lake

- Dataset `camara/orgaos`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`sigla` não é única** (3.118 siglas para 3.895 órgãos); junte por `uri`.
- **Datas em formato datetime** (`2020-03-20T00:00:00`) enquanto outras tabelas usam só a data.
- Conferido em 2026-12-09 com o fetcher 0.1.0 (3.895 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

org = pl.read_parquet("lake/camara/orgaos/**/*.parquet", hive_partitioning=True)
org.group_by("tipoorgao").len().sort("len", descending=True).head(10)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
