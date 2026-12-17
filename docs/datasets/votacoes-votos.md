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
    - {coluna: nome_deputado, categoria: "nome parlamentar do deputado"}
    - {coluna: voto, categoria: "voto individual do parlamentar (registro público)"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Votos dos deputados nas votações nominais

## Resumo

Voto de cada deputado nas votações nominais, a partir de 2001. Junta-se a `votacoes` por `codigo_votacao`.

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
| Dados pessoais | `nome_deputado` (nome parlamentar do deputado); `voto` (voto individual do parlamentar (registro público)) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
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

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_votacao` | `idVotacao` | texto | Código da votação, no formato <proposição ou evento>-<sequência>. | — | — |
| `url_api_votacao` | `uriVotacao` | texto | Endereço da API de dados abertos da Câmara (v2) da votação. | — | — |
| `data_hora_voto` | `dataHoraVoto` | data e hora | Data e hora do voto, no horário de Brasília da fonte, sem conversão. | — | — |
| `voto` | `voto` | texto | Voto do deputado: Sim, Não, Abstenção, Obstrução ou Artigo 17 (voto do presidente da sessão); vazio em parte das linhas. | — | — |
| `codigo_deputado` | `deputado_id` | texto | Código do deputado na API da Câmara. | — | — |
| `url_api_deputado` | `deputado_uri` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado. | — | — |
| `nome_deputado` | `deputado_nome` | texto | Nome parlamentar do deputado. | — | — |
| `sigla_partido` | `deputado_siglaPartido` | texto | Sigla do partido do deputado na data da votação. | — | — |
| `url_api_partido` | `deputado_uriPartido` | texto | Endereço da API do partido do deputado. | — | — |
| `sigla_uf` | `deputado_siglaUf` | texto | Sigla da unidade da federação do deputado. | — | — |
| `codigo_legislatura` | `deputado_idLegislatura` | texto | Número da legislatura em que o deputado votou. | — | — |
| `url_foto_deputado` | `deputado_urlFoto` | texto | Endereço da foto do deputado. | — | — |

## No lake

- Dataset `camara/votacoes-votos`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/votacoes-votos.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_voto`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.

- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Só votação nominal.** Votações simbólicas não aparecem aqui.
- **`Artigo 17`** é o voto do presidente da sessão (art. 17 do Regimento), que só vota em casos específicos; não o conte como `Sim`.
- O partido e a UF são os do momento da votação, não os atuais do deputado.
- Conferido em 2026-12-09 com o fetcher 0.1.0, no arquivo 2012 (22.729 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (9 arquivos anuais, de 2001 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

votos = pl.scan_parquet(
    "lake/camara/votacoes-votos/**/*.parquet", hive_partitioning=True
)
por_partido = (
    votos.filter(pl.col("ano") == 2024)
    .group_by("sigla_partido", "voto")
    .agg(pl.len().alias("votos"))
    .sort("votos", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
