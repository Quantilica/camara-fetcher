---
dataset:
  id: votacoes
  fonte: camara
  titulo: "Votações da Câmara"
  resumo: "Uma linha por votação (no Plenário ou em comissão), com data, órgão, resultado e contagem de votos."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1984", fim: em-curso}
  unidade: "uma votação"
  granularidade: {espacial: "nacional (órgão votante)", temporal: "dia"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [id], colunas: 20}
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Votações da Câmara

## Resumo

Registro de cada votação a partir de 1984: quando e em que órgão ocorreu, se foi aprovada e quantos votos teve. Os votos de cada deputado estão em `votacoes-votos`; as orientações das bancadas, em `votacoes-orientacoes`; as proposições votadas, em `votacoes-objetos` e `votacoes-proposicoes`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/votacoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1984 a em-curso |
| Unidade (uma linha) | uma votação |
| Granularidade | espacial: nacional (órgão votante); temporal: dia |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `id` |
| Colunas | 20 |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoes/csv/votacoes-<AAAA>.csv`.
- **No bruto:** `votacoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1984) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 5.434 linhas com 5.434 `id` distintos, em 59 órgãos.
- `votossim`, `votosnao` e `votosoutros` valem `0` nas votações simbólicas (sem painel); não indicam votação sem votos.
- `idevento` vale `0` quando a votação não tem evento (98 linhas sem `urievento` em 2012); `ultimaapresentacaoproposicao_idproposicao` vale `0` quando não há proposição (2.388 linhas em 2012).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Identificador da votação (`<código>-<sequência>`) | texto | todo |
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `data` | `data` | texto | Data da votação | AAAA-MM-DD | todo |
| `datahoraregistro` | `dataHoraRegistro` | texto | Data e hora do registro da votação | AAAA-MM-DDThh:mm:ss | todo |
| `idorgao` | `idOrgao` | texto | Código do órgão em que houve a votação | inteiro como texto | todo |
| `uriorgao` | `uriOrgao` | texto | Endereço da API v2 do órgão | URL | todo |
| `siglaorgao` | `siglaOrgao` | texto | Sigla do órgão | texto (PLEN, comissões) | todo |
| `idevento` | `idEvento` | texto | Código do evento (sessão ou reunião); `0` quando não há | inteiro como texto | todo |
| `urievento` | `uriEvento` | texto | Endereço da API v2 do evento | URL | todo |
| `aprovacao` | `aprovacao` | texto | `1` se a votação aprovou a matéria, `0` se não | 0, 1 | todo |
| `votossim` | `votosSim` | texto | Votos favoráveis | contagem | todo |
| `votosnao` | `votosNao` | texto | Votos contrários | contagem | todo |
| `votosoutros` | `votosOutros` | texto | Abstenções e outros votos | contagem | todo |
| `descricao` | `descricao` | texto | Descrição do resultado da votação | texto livre | todo |
| `ultimaaberturavotacao_datahoraregistro` | `ultimaAberturaVotacao_dataHoraRegistro` | texto | Data e hora da última abertura de votação registrada antes desta | AAAA-MM-DDThh:mm:ss | todo |
| `ultimaaberturavotacao_descricao` | `ultimaAberturaVotacao_descricao` | texto | Descrição da abertura de votação | texto | todo |
| `ultimaapresentacaoproposicao_datahoraregistro` | `ultimaApresentacaoProposicao_dataHoraRegistro` | texto | Data e hora da última apresentação de proposição à votação | AAAA-MM-DDThh:mm:ss | todo |
| `ultimaapresentacaoproposicao_descricao` | `ultimaApresentacaoProposicao_descricao` | texto | Descrição da apresentação da proposição | texto livre | todo |
| `ultimaapresentacaoproposicao_idproposicao` | `ultimaApresentacaoProposicao_idProposicao` | texto | Código da proposição apresentada; `0` quando não há | inteiro como texto | todo |
| `ultimaapresentacaoproposicao_uriproposicao` | `ultimaApresentacaoProposicao_uriProposicao` | texto | Endereço da API v2 da proposição | URL | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/votacoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Zero não é ausência.** `idevento` e `ultimaapresentacaoproposicao_idproposicao` usam `0` para "sem"; filtre por `urievento` e `uriproposicao` nulos.
- **Votação simbólica tem contagem zerada.** Para votos individuais use `votacoes-votos`, que só existe para votação nominal (86 votações em 2012).
- `ultimaaberturavotacao_*` está vazia na maioria das linhas (4.731 de 5.434 em 2012).
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (5.434 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

vot = pl.scan_parquet("lake/camara/votacoes/**/*.parquet", hive_partitioning=True)
plenario = (
    vot.filter((pl.col("ano") == 2024) & (pl.col("siglaorgao") == "PLEN"))
    .group_by("aprovacao")
    .agg(pl.len().alias("votacoes"))
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
