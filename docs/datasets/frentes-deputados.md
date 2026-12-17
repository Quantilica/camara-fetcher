---
dataset:
  id: frentes-deputados
  fonte: camara
  titulo: "Membros das frentes parlamentares"
  resumo: "Uma linha por deputado membro de cada frente."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2003", fim: em-curso}
  unidade: "a participação de um deputado numa frente"
  granularidade: {espacial: "deputado (UF)", temporal: "legislatura"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 14}
  dados_pessoais:
    - {coluna: nome_deputado, categoria: "nome parlamentar do membro"}
    - {coluna: codigo_deputado, categoria: "código do deputado membro"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Membros das frentes parlamentares

## Resumo

Quem participa de cada frente parlamentar (arquivo de cerca de 98 MB). Junta-se a `frentes` por `codigo_frente`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/frentes-deputados` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2003 a em-curso |
| Unidade (uma linha) | a participação de um deputado numa frente |
| Granularidade | espacial: deputado (UF); temporal: legislatura |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | — |
| Dados pessoais | `nome_deputado` (nome parlamentar do membro); `codigo_deputado` (código do deputado membro) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/frentesDeputados/csv/frentesDeputados.csv`.
- **No bruto:** `frentes-deputados@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- Arquivo único de 98 MB: 260.558 linhas, 1.225 frentes e 1.478 deputados em 2026-12-17. A conferência de 2026-12-09 usou só os primeiros 6 MB (15.918 linhas); a conversão tipada de 2026-12-17 leu o arquivo inteiro.
- `data_inicio` e `data_fim` vêm vazias em todas as linhas (conferido em 2026-12-17).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_frente` | `id` | texto | Código da frente parlamentar na API da Câmara; junta com codigo_frente de frentes. | — | — |
| `url_api_frente` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) da frente. | — | — |
| `nome_frente` | `titulo` | texto | Nome da frente parlamentar. | — | — |
| `codigo_deputado` | `deputado_.id` | texto | Código do deputado membro da frente na API da Câmara. | — | — |
| `url_api_deputado` | `deputado_.uri` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado. | — | — |
| `url_api_partido` | `deputado_.uriPartido` | texto | Endereço da API de dados abertos da Câmara (v2) do partido do deputado. | — | — |
| `nome_deputado` | `deputado_.nome` | texto | Nome parlamentar do deputado. | — | — |
| `sigla_uf` | `deputado_.siglaUf` | texto | Sigla da unidade da federação do deputado. | — | — |
| `codigo_legislatura` | `deputado_.idLegislatura` | texto | Número da legislatura a que se refere a participação do deputado. | — | — |
| `url_foto_deputado` | `deputado_.urlFoto` | texto | Endereço da foto do deputado. | — | — |
| `codigo_cargo` | `deputado_.codTitulo` | texto | Código do papel do deputado na frente (por exemplo 1004 para membro e 14 para coordenador). | — | — |
| `descricao_cargo` | `deputado_.titulo` | texto | Papel do deputado na frente (Membro ou Coordenador; a fonte traz também a grafia Coordernador). | — | — |
| `data_inicio` | `dataInicio` | data | Data de início da participação do deputado na frente; vazia em todos os registros observados. | — | — |
| `data_fim` | `dataFim` | data | Data de fim da participação do deputado na frente; vazia em todos os registros observados. | — | — |

## No lake

- Dataset `camara/frentes-deputados`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/frentes-deputados.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data_inicio`, `data_fim`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente. As colunas `deputado_.id`, `deputado_.uri`... da fonte (com ponto) viram `codigo_deputado`, `url_api_deputado`...
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Nome de coluna com ponto na fonte** (`deputado_.id`); o contrato casa o nome com o ponto (`nome_na_fonte`) e o lake grava `codigo_deputado`.
- **Dado pessoal publicado como está** (nome e código do deputado membro).
- Conferido em 2026-12-09 com o fetcher 0.1.0 em amostra de 6 MB (15.918 linhas, lake = bruto); o arquivo inteiro não foi baixado.
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

fd = pl.scan_parquet(
    "lake/camara/frentes-deputados/**/*.parquet", hive_partitioning=True
)
fd.group_by("codigo_frente", "nome_frente").agg(pl.col("codigo_deputado").n_unique().alias("membros")).sort(
    "membros", descending=True
).head(10).collect()
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
