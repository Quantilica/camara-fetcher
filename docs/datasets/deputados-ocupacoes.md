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
    - {coluna: id, categoria: "código do deputado ligado à ocupação"}
    - {coluna: titulo, categoria: "ocupação declarada pelo deputado"}
    - {coluna: entidade, categoria: "entidade em que trabalhou"}
  eras: []
  revisado_em: 2026-12-09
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
| Dados pessoais | `id` (código do deputado ligado à ocupação); `titulo` (ocupação declarada pelo deputado); `entidade` (entidade em que trabalhou) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/deputadosOcupacoes/csv/deputadosOcupacoes.csv`.
- **No bruto:** `deputados-ocupacoes@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 37.943 linhas para 7.898 deputados em 2026-12-09; `titulo` vazio em 2.870 e `entidade` em 11.276.
- `anoinicio` e `anofim` são texto digitado livremente: há valores como `20deabrild`, `03/2006` e `sepeloSTFe`.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Código do deputado | inteiro como texto | todo |
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `titulo` | `titulo` | texto | Ocupação ou cargo declarado | texto livre | todo |
| `entidade` | `entidade` | texto | Entidade em que exerceu a ocupação | texto livre | todo |
| `entidadeuf` | `entidadeUF` | texto | UF da entidade | AC...TO | todo |
| `entidadepais` | `entidadePais` | texto | País da entidade | texto (`BRASIL`) | todo |
| `anoinicio` | `anoInicio` | texto | Ano de início da ocupação, digitado livremente | texto (há valores como `20deabrild`) | todo |
| `anofim` | `anoFim` | texto | Ano de fim da ocupação, digitado livremente | texto (há valores como `03/2006`) | todo |
| `ano` | carimbo do nome do arquivo | inteiro | Ano da versão vigente do arquivo (`@AAAAMMDD`); é a partição | AAAA | todo |

## No lake

- Dataset `camara/deputados-ocupacoes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente. O `ano` da partição não tem relação com `anoinicio` e `anofim`.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Anos são texto livre.** Não converta `anoinicio` e `anofim` direto para inteiro; 327 e 283 valores distintos em 2026-12-09, parte deles não é ano.
- **Dado pessoal publicado como está** (histórico profissional associado ao deputado).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (37.943 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

oc = pl.read_parquet(
    "lake/camara/deputados-ocupacoes/**/*.parquet", hive_partitioning=True
)
oc.filter(pl.col("anoinicio").str.contains(r"^\d{4}$")).group_by(
    "anoinicio"
).len().sort("anoinicio").tail(5)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
