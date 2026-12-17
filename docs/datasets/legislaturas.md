---
dataset:
  id: legislaturas
  fonte: camara
  titulo: "Legislaturas"
  resumo: "Uma linha por legislatura, com início, fim e ano da eleição."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1826", fim: em-curso}
  unidade: "uma legislatura"
  granularidade: {espacial: "nacional", temporal: "legislatura"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [codigo_legislatura], colunas: 5}
  unidades_de_medida:
    ano_eleicao: "ano"
  dados_pessoais: nenhum
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Legislaturas

## Resumo

As 58 legislaturas, da primeira (1826) à 58ª (2027-2031), já cadastrada em 2026-12-09.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/legislaturas` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1826 a em-curso |
| Unidade (uma linha) | uma legislatura |
| Granularidade | espacial: nacional; temporal: legislatura |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `codigo_legislatura` |
| Colunas | 5 |
| Unidades de medida | `ano_eleicao`: ano |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/legislaturas/csv/legislaturas.csv`.
- **No bruto:** `legislaturas@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 58 linhas em 2026-12-09.
- `url_api` vem com `%s` antes do número (`.../legislaturas/%s58`), defeito da fonte.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_legislatura` | `idLegislatura` | texto | Número da legislatura (1 a 58), como a Câmara o publica. | — | — |
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) desta legislatura; vem com %s antes do número (defeito da fonte), então não serve como endereço; use codigo_legislatura. | — | — |
| `data_inicio` | `dataInicio` | data | Data de início da legislatura. | — | — |
| `data_fim` | `dataFim` | data | Data de fim da legislatura. | — | — |
| `ano_eleicao` | `anoEleicao` | inteiro | Ano da eleição que elegeu os deputados da legislatura. | ano | — |

## No lake

- Dataset `camara/legislaturas`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/legislaturas.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data_inicio`, `data_fim`; inteiros (`int32`): `ano_eleicao`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`url_api` está quebrada** (`%s` antes do número); use `codigo_legislatura`.
- A legislatura seguinte entra na tabela antes de começar (a 58ª, em 2027-02-01, já existe).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (58 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

leg = pl.read_parquet("lake/camara/legislaturas/**/*.parquet", hive_partitioning=True)
leg.sort("data_inicio").tail(3)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
