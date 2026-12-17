---
dataset:
  id: deputados-ocupacoes
  fonte: camara
  titulo: "Ocupações anteriores dos deputados"
  resumo: "Uma linha por ocupação ou cargo declarado por deputado, com a entidade e os anos."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1826", fim: em-curso}
  unidade: "uma ocupação de um deputado"
  granularidade: {espacial: "entidade (UF e país)", temporal: "ano"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 8}
  dados_pessoais:
    - {coluna: codigo_deputado, categoria: "código do deputado ligado à ocupação"}
    - {coluna: titulo_ocupacao, categoria: "ocupação declarada pelo deputado"}
    - {coluna: nome_entidade, categoria: "entidade em que trabalhou"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Ocupações anteriores dos deputados

## Resumo

Histórico profissional que cada deputado declara à Câmara. Arquivo único.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/deputados-ocupacoes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1826 a em-curso |
| Unidade (uma linha) | uma ocupação de um deputado |
| Granularidade | espacial: entidade (UF e país); temporal: ano |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 8 |
| Unidades de medida | — |
| Dados pessoais | `codigo_deputado` (código do deputado ligado à ocupação); `titulo_ocupacao` (ocupação declarada pelo deputado); `nome_entidade` (entidade em que trabalhou) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/deputadosOcupacoes/csv/deputadosOcupacoes.csv`.
- **No bruto:** `deputados-ocupacoes@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 37.943 linhas para 7.898 deputados em 2026-12-09; `titulo_ocupacao` vazio em 2.870 e `nome_entidade` em 11.276.
- `ano_inicio` e `ano_fim` são texto digitado livremente: há valores como `20deabrild`, `03/2006` e `sepeloSTFe`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_deputado` | `id` | texto | Código do deputado na API da Câmara; se repete uma vez por ocupação. | — | — |
| `url_api_deputado` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado. | — | — |
| `titulo_ocupacao` | `titulo` | texto | Título da ocupação ou do cargo exercido (texto livre, como declarado). | — | — |
| `nome_entidade` | `entidade` | texto | Nome da entidade (empresa, órgão ou instituição) em que a ocupação foi exercida. | — | — |
| `sigla_uf_entidade` | `entidadeUF` | texto | Sigla da unidade da federação da entidade, como a fonte publica (a caixa nem sempre é maiúscula). | — | — |
| `nome_pais_entidade` | `entidadePais` | texto | Nome do país da entidade (BRASIL em todos os registros observados). | — | — |
| `ano_inicio` | `anoInicio` | texto | Ano de início da ocupação, digitado livremente e por isso texto: há valores como 20deabrild e 1979e1983 em cerca de 0,5% das linhas. | — | — |
| `ano_fim` | `anoFim` | texto | Ano de fim da ocupação, digitado livremente e por isso texto: há valores como 03/2006 e 1970edoInt em cerca de 0,5% das linhas. | — | — |

## No lake

- Dataset `camara/deputados-ocupacoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/deputados-ocupacoes.columns.toml`), com nomes descritivos em português.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente. O `ano` da partição não tem relação com `ano_inicio` e `ano_fim`.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Anos são texto livre.** Não converta `ano_inicio` e `ano_fim` direto para inteiro (o lake os mantém como texto); 327 e 283 valores distintos em 2026-12-09, parte deles não é ano.
- **Dado pessoal publicado como está** (histórico profissional associado ao deputado).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (37.943 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

oc = pl.read_parquet(
    "lake/camara/deputados-ocupacoes/**/*.parquet", hive_partitioning=True
)
oc.filter(pl.col("ano_inicio").str.contains(r"^\d{4}$")).group_by(
    "ano_inicio"
).len().sort("ano_inicio").tail(5)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
