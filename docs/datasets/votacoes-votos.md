---
dataset:
  id: votacoes-votos
  fonte: camara
  titulo: "Votos dos deputados nas votações nominais"
  resumo: "Uma linha por deputado e votação nominal, com o voto, o partido e a UF."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2001", fim: em-curso}
  unidade: "o voto de um deputado numa votação"
  granularidade: {espacial: "deputado (partido e UF)", temporal: "data e hora do voto"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [], colunas: 12}
  dados_pessoais:
    - {coluna: deputado_nome, categoria: "nome parlamentar do deputado"}
    - {coluna: voto, categoria: "voto individual do parlamentar (registro público)"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Votos dos deputados nas votações nominais

## Resumo

Voto de cada deputado nas votações nominais, a partir de 2001. Junta-se a `votacoes` por `idvotacao` = `id`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/votacoes-votos` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2001 a em-curso |
| Unidade (uma linha) | o voto de um deputado numa votação |
| Granularidade | espacial: deputado (partido e UF); temporal: data e hora do voto |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 12 |
| Unidades de medida | — |
| Dados pessoais | `deputado_nome` (nome parlamentar do deputado); `voto` (voto individual do parlamentar (registro público)) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/votacoesVotos/csv/votacoesVotos-<AAAA>.csv`.
- **No bruto:** `votacoes-votos_<AAAA>@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; os anteriores (desde 2001) ficam no grupo `historico` (`quantilica camara sync historico`).

## Conteúdo

- Em 2012: 22.729 linhas, 86 votações e 555 deputados.
- `voto` tem cinco valores em 2012 (`Sim`, `Não`, `Abstenção`, `Obstrução`, `Artigo 17`) e vem vazio em 384 linhas.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `idvotacao` | `idVotacao` | texto | Identificador da votação | texto; junta com `votacoes.id` | todo |
| `urivotacao` | `uriVotacao` | texto | Endereço da API v2 da votação | URL | todo |
| `datahoravoto` | `dataHoraVoto` | texto | Data e hora do voto do deputado | AAAA-MM-DDThh:mm:ss | todo |
| `voto` | `voto` | texto | Voto do deputado | Sim, Não, Abstenção, Obstrução, Artigo 17; vazio em 384 linhas de 2012 | todo |
| `deputado_id` | `deputado_id` | texto | Código do deputado | inteiro como texto | todo |
| `deputado_uri` | `deputado_uri` | texto | Endereço da API v2 do deputado | URL | todo |
| `deputado_nome` | `deputado_nome` | texto | Nome parlamentar do deputado | texto | todo |
| `deputado_siglapartido` | `deputado_siglaPartido` | texto | Partido do deputado na data do voto | texto | todo |
| `deputado_uripartido` | `deputado_uriPartido` | texto | Endereço da API v2 do partido | URL | todo |
| `deputado_siglauf` | `deputado_siglaUf` | texto | UF do deputado | AC...TO | todo |
| `deputado_idlegislatura` | `deputado_idLegislatura` | texto | Legislatura em que o deputado votou | inteiro como texto | todo |
| `deputado_urlfoto` | `deputado_urlFoto` | texto | Endereço da foto do deputado | URL | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/votacoes-votos`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Só votação nominal.** Votações simbólicas não aparecem aqui.
- **`Artigo 17`** é o voto do presidente da sessão (art. 17 do Regimento), que só vota em casos específicos; não o conte como `Sim`.
- O partido e a UF são os do momento da votação, não os atuais do deputado.
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (22.729 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

votos = pl.scan_parquet(
    "lake/camara/votacoes-votos/**/*.parquet", hive_partitioning=True
)
por_partido = (
    votos.filter(pl.col("ano") == 2024)
    .group_by("deputado_siglapartido", "voto")
    .agg(pl.len().alias("votos"))
    .sort("votos", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
