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
  lake: {estado: convertido, particoes: [ano], chave: [codigo_votacao], colunas: 20}
  unidades_de_medida:
    quantidade_votos_sim: "votos"
    quantidade_votos_nao: "votos"
    quantidade_votos_outros: "votos"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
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
| Chave | `codigo_votacao` |
| Colunas | 20 |
| Unidades de medida | `quantidade_votos_sim`: votos; `quantidade_votos_nao`: votos; `quantidade_votos_outros`: votos |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoes/csv/votacoes-<AAAA>.csv`.
- **No bruto:** `votacoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1984) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 5.434 linhas com 5.434 `codigo_votacao` distintos, em 59 órgãos.
- `quantidade_votos_sim`, `quantidade_votos_nao` e `quantidade_votos_outros` valem `0` nas votações simbólicas (sem painel); não indicam votação sem votos.
- `codigo_evento` vale `0` quando a votação não tem evento (98 linhas sem `url_api_evento` em 2012); `codigo_proposicao_ultima_apresentacao` vale `0` quando não há proposição (2.388 linhas em 2012).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_votacao` | `id` | texto | Código da votação, no formato <proposição ou evento>-<sequência>. | — | — |
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) da votação. | — | — |
| `data` | `data` | data | Data da votação. | — | — |
| `data_hora_registro` | `dataHoraRegistro` | data e hora | Data e hora do registro da votação, no horário de Brasília da fonte, sem conversão. | — | — |
| `codigo_orgao` | `idOrgao` | texto | Código do órgão em que houve a votação. | — | — |
| `url_api_orgao` | `uriOrgao` | texto | Endereço da API do órgão. | — | — |
| `sigla_orgao` | `siglaOrgao` | texto | Sigla do órgão (PLEN, comissões etc.). | — | — |
| `codigo_evento` | `idEvento` | texto | Código do evento (sessão ou reunião); 0 quando a votação não tem evento. | — | — |
| `url_api_evento` | `uriEvento` | texto | Endereço da API do evento; vazio quando não há evento. | — | — |
| `foi_aprovada` | `aprovacao` | lógico | Verdadeiro quando a votação aprovou a matéria; vazio quando a fonte não informa o resultado. | — | — |
| `quantidade_votos_sim` | `votosSim` | inteiro | Votos favoráveis; 0 nas votações simbólicas, que não têm painel. | votos | — |
| `quantidade_votos_nao` | `votosNao` | inteiro | Votos contrários; 0 nas votações simbólicas, sem painel. | votos | — |
| `quantidade_votos_outros` | `votosOutros` | inteiro | Abstenções e outros votos; 0 nas votações simbólicas, sem painel. | votos | — |
| `descricao_resultado` | `descricao` | texto | Descrição do resultado da votação. | — | — |
| `data_hora_ultima_abertura` | `ultimaAberturaVotacao_dataHoraRegistro` | data e hora | Data e hora do registro da última abertura de votação, no horário de Brasília da fonte, sem conversão. | — | — |
| `descricao_ultima_abertura` | `ultimaAberturaVotacao_descricao` | texto | Descrição da última abertura de votação. | — | — |
| `data_hora_ultima_apresentacao` | `ultimaApresentacaoProposicao_dataHoraRegistro` | data e hora | Data e hora do registro da última apresentação de proposição à votação, no horário de Brasília da fonte, sem conversão. | — | — |
| `descricao_ultima_apresentacao` | `ultimaApresentacaoProposicao_descricao` | texto | Descrição da última apresentação de proposição à votação (texto longo, às vezes um parecer). | — | — |
| `codigo_proposicao_ultima_apresentacao` | `ultimaApresentacaoProposicao_idProposicao` | texto | Código da proposição da última apresentação; 0 quando não há. | — | — |
| `url_api_proposicao_ultima_apresentacao` | `ultimaApresentacaoProposicao_uriProposicao` | texto | Endereço da API da proposição da última apresentação. | — | — |

## No lake

- Dataset `camara/votacoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/votacoes.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data`; instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_registro`, `data_hora_ultima_abertura`, `data_hora_ultima_apresentacao`; inteiros (`int32`): `quantidade_votos_sim`, `quantidade_votos_nao`, `quantidade_votos_outros`; indicadores lógicos (`bool`): `foi_aprovada`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Zero não é ausência.** `codigo_evento` e `codigo_proposicao_ultima_apresentacao` usam `0` para "sem"; filtre por `url_api_evento` e `uriproposicao` nulos.
- **`foi_aprovada` é lógico** (`1` aprovada, `0` não) e fica nula quando a fonte não informa o resultado (47 das 10.372 votações de 2024).
- **Votação simbólica tem contagem zerada.** Para votos individuais use `votacoes-votos`, que só existe para votação nominal (86 votações em 2012).
- `ultimaaberturavotacao_*` está vazia na maioria das linhas (4.731 de 5.434 em 2012).
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (5.434 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (41 arquivos anuais, de 1984 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

vot = pl.scan_parquet("lake/camara/votacoes/**/*.parquet", hive_partitioning=True)
plenario = (
    vot.filter((pl.col("ano") == 2024) & (pl.col("sigla_orgao") == "PLEN"))
    .group_by("foi_aprovada")
    .agg(pl.len().alias("votacoes"))
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
