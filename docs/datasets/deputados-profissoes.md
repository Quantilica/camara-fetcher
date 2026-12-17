---
dataset:
  id: deputados-profissoes
  fonte: camara
  titulo: "Profissões dos deputados"
  resumo: "Uma linha por profissão informada por deputado."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1826", fim: em-curso}
  unidade: "uma profissão de um deputado"
  granularidade: {espacial: "deputado", temporal: "data do registro"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 5}
  dados_pessoais:
    - {coluna: codigo_deputado, categoria: "código do deputado ligado à profissão"}
    - {coluna: nome_profissao, categoria: "profissão declarada pelo deputado"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Profissões dos deputados

## Resumo

Profissões que os deputados declaram, com o código de profissão. Arquivo único.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/deputados-profissoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1826 a em-curso |
| Unidade (uma linha) | uma profissão de um deputado |
| Granularidade | espacial: deputado; temporal: data do registro |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 5 |
| Unidades de medida | — |
| Dados pessoais | `codigo_deputado` (código do deputado ligado à profissão); `nome_profissao` (profissão declarada pelo deputado) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/deputadosProfissoes/csv/deputadosProfissoes.csv`.
- **No bruto:** `deputados-profissoes@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 12.765 linhas para 7.898 deputados em 2026-12-09; 173 códigos de profissão.
- `data_hora_registro` e `nome_profissao` vazios em 1.066 linhas, com `codigo_tipo_profissao` = `0`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `url_api_deputado` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado. | — | — |
| `codigo_deputado` | `id` | texto | Código do deputado na API da Câmara; se repete uma vez por profissão. | — | — |
| `data_hora_registro` | `dataHora` | data e hora | Data e hora do registro da profissão, no horário de Brasília da fonte, sem conversão; vazia em parte das linhas. | — | — |
| `codigo_tipo_profissao` | `codTipoProfissao` | texto | Código da profissão na tabela da Câmara; 0 quando nenhuma profissão foi informada. | — | — |
| `nome_profissao` | `titulo` | texto | Nome da profissão declarada pelo deputado. | — | — |

## No lake

- Dataset `camara/deputados-profissoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/deputados-profissoes.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_registro`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`0` é "sem profissão informada"**, não uma profissão.
- **Dado pessoal publicado como está** (profissão do deputado).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (12.765 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

prof = pl.read_parquet(
    "lake/camara/deputados-profissoes/**/*.parquet", hive_partitioning=True
)
prof.filter(pl.col("codigo_tipo_profissao") != "0").group_by("nome_profissao").len().sort(
    "len", descending=True
).head(10)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
