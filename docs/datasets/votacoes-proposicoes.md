---
dataset:
  id: votacoes-proposicoes
  fonte: camara
  titulo: "Proposições afetadas pelas votações"
  resumo: "Uma linha por proposição afetada por cada votação."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1984", fim: em-curso}
  unidade: "uma proposição afetada por uma votação"
  granularidade: {espacial: "nacional", temporal: "dia"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 12}
  unidades_de_medida:
    numero_proposicao: "número"
    ano_proposicao: "ano"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Proposições afetadas pelas votações

## Resumo

Proposições que a votação afetou (por exemplo, a que recebeu a emenda votada). Junta-se a `votacoes` por `codigo_votacao` e a `proposicoes` por `codigo_proposicao`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/votacoes-proposicoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1984 a em-curso |
| Unidade (uma linha) | uma proposição afetada por uma votação |
| Granularidade | espacial: nacional; temporal: dia |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 12 |
| Unidades de medida | `numero_proposicao`: número; `ano_proposicao`: ano |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoesProposicoes/csv/votacoesProposicoes-<AAAA>.csv`.
- **No bruto:** `votacoes-proposicoes_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 1984) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 3.711 linhas, 3.673 votações e 2.276 proposições.
- `ano_proposicao` vai de 1990 a 2024 em 2012: a votação de um ano pode afetar proposições bem anteriores.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_votacao` | `idVotacao` | texto | Código da votação, no formato <proposição ou evento>-<sequência>. | — | — |
| `url_api_votacao` | `uriVotacao` | texto | Endereço da API de dados abertos da Câmara (v2) da votação. | — | — |
| `data` | `data` | data | Data da votação. | — | — |
| `descricao_resultado` | `descricao` | texto | Descrição do resultado da votação. | — | — |
| `codigo_proposicao` | `proposicao_id` | texto | Código da proposição afetada pela votação na API da Câmara. | — | — |
| `url_api_proposicao` | `proposicao_uri` | texto | Endereço da API da proposição afetada. | — | — |
| `titulo_proposicao` | `proposicao_titulo` | texto | Título da proposição afetada (tipo, número e ano). | — | — |
| `ementa_proposicao` | `proposicao_ementa` | texto | Ementa da proposição afetada. | — | — |
| `codigo_tipo_proposicao` | `proposicao_codTipo` | texto | Código do tipo da proposição afetada. | — | — |
| `sigla_tipo_proposicao` | `proposicao_siglaTipo` | texto | Sigla do tipo da proposição afetada. | — | — |
| `numero_proposicao` | `proposicao_numero` | inteiro | Número da proposição afetada dentro do tipo e do ano. | número | — |
| `ano_proposicao` | `proposicao_ano` | inteiro | Ano da proposição afetada. | ano | — |

## No lake

- Dataset `camara/votacoes-proposicoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/votacoes-proposicoes.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data`; inteiros (`int32`): `numero_proposicao`, `ano_proposicao`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Não confunda com `votacoes-objetos`** (o que foi votado); aqui está o que foi afetado.
- Nem toda votação aparece (3.673 das 5.434 de 2012).
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (3.711 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (40 arquivos anuais, de 1984 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

vp = pl.scan_parquet(
    "lake/camara/votacoes-proposicoes/**/*.parquet", hive_partitioning=True
)
vp.filter(pl.col("ano") == 2024).select(
    "codigo_votacao", "titulo_proposicao", "ementa_proposicao"
).head(5).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
