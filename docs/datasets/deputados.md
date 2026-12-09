---
dataset:
  id: deputados
  fonte: camara
  titulo: "Deputados (todos os que já exerceram mandato)"
  resumo: "Uma linha por deputado que a Câmara cadastra, com nome, sexo, nascimento e legislaturas."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "1826", fim: em-curso}
  unidade: "um deputado"
  granularidade: {espacial: "naturalidade (UF e município)", temporal: "legislatura"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [uri], colunas: 13}
  dados_pessoais:
    - {coluna: nome, categoria: "nome parlamentar"}
    - {coluna: nomecivil, categoria: "nome civil completo"}
    - {coluna: cpf, categoria: "CPF do deputado (vazio na versão de 2026-12-09)"}
    - {coluna: datanascimento, categoria: "data de nascimento"}
    - {coluna: datafalecimento, categoria: "data de falecimento"}
    - {coluna: siglasexo, categoria: "sexo"}
    - {coluna: ufnascimento, categoria: "UF de nascimento"}
    - {coluna: municipionascimento, categoria: "município de nascimento"}
    - {coluna: urlredesocial, categoria: "redes sociais do deputado"}
    - {coluna: urlwebsite, categoria: "site do deputado"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Deputados (todos os que já exerceram mandato)

## Resumo

Cadastro dos deputados (7.890 em 2026-12-09), do Império à 57ª legislatura. Arquivo único, regerado toda noite.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/deputados` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 1826 a em-curso |
| Unidade (uma linha) | um deputado |
| Granularidade | espacial: naturalidade (UF e município); temporal: legislatura |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `uri` |
| Colunas | 13 |
| Unidades de medida | — |
| Dados pessoais | `nome` (nome parlamentar); `nomecivil` (nome civil completo); `cpf` (CPF do deputado (vazio na versão de 2026-12-09)); `datanascimento` (data de nascimento); `datafalecimento` (data de falecimento); `siglasexo` (sexo); `ufnascimento` (UF de nascimento); `municipionascimento` (município de nascimento); `urlredesocial` (redes sociais do deputado); `urlwebsite` (site do deputado) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/deputados/csv/deputados.csv`.
- **No bruto:** `deputados@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 7.890 linhas e 7.890 `uri` distintos em 2026-12-09.
- `cpf` vem vazio em todas as linhas nesta versão. O conteúdo anterior do arquivo, com CPF, fica no bruto (as versões não são apagadas).
- `datanascimento` vazia em 884 linhas; datas desde 1753.
- O código do deputado (`id`) não é coluna: está no fim de `uri` (`.../deputados/<id>`).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `nome` | `nome` | texto | Nome parlamentar | texto | todo |
| `idlegislaturainicial` | `idLegislaturaInicial` | texto | Primeira legislatura do deputado | inteiro como texto | todo |
| `idlegislaturafinal` | `idLegislaturaFinal` | texto | Última legislatura do deputado | inteiro como texto | todo |
| `nomecivil` | `nomeCivil` | texto | Nome civil completo | texto | todo |
| `cpf` | `cpf` | texto | CPF do deputado; **vazio em todas as 7.890 linhas** na versão de 2026-12-09 | texto | todo |
| `siglasexo` | `siglaSexo` | texto | Sexo | F, M | todo |
| `urlredesocial` | `urlRedeSocial` | texto | Endereços de redes sociais, separados por vírgula | URLs | todo |
| `urlwebsite` | `urlWebsite` | texto | Endereço do site; pode vir com texto antes da URL | texto | todo |
| `datanascimento` | `dataNascimento` | texto | Data de nascimento | AAAA-MM-DD; vazia em 884 linhas | todo |
| `datafalecimento` | `dataFalecimento` | texto | Data de falecimento | AAAA-MM-DD | todo |
| `ufnascimento` | `ufNascimento` | texto | UF de nascimento | AC...TO | todo |
| `municipionascimento` | `municipioNascimento` | texto | Município de nascimento | texto | todo |
| `ano` | carimbo do nome do arquivo | inteiro | Ano da versão vigente do arquivo (`@AAAAMMDD`); é a partição | AAAA | todo |

## No lake

- Dataset `camara/deputados`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente, então cada ano guarda a última versão que a coleta viu nele.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Dado pessoal publicado como está.** Nome civil, data de nascimento, falecimento, sexo, naturalidade e CPF (quando preenchido) seguem como a fonte os publica.
- **CPF vazio.** Em 2026-12-09 todas as linhas têm `cpf` vazio; o CPF do deputado aparece, para quem tem cota, na coluna `cpf` de `cota-parlamentar`.
- **`nome` não é único** (7.551 nomes para 7.890 deputados): junte por `uri`.
- **Instantâneo.** Cada arquivo é o cadastro do dia; mudanças de nome ou de redes sociais substituem o valor anterior na partição do ano.
- Conferido em 2026-12-09 com o fetcher 0.1.0 (7.890 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

dep = pl.read_parquet("lake/camara/deputados/**/*.parquet", hive_partitioning=True)
por_uf = (
    dep.filter(pl.col("idlegislaturafinal") == "57")
    .group_by("ufnascimento")
    .len()
    .sort("len", descending=True)
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
