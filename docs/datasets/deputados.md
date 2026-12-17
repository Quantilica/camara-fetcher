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
  lake: {estado: convertido, particoes: [ano], chave: [url_api], colunas: 13}
  dados_pessoais:
    - {coluna: nome_parlamentar, categoria: "nome parlamentar"}
    - {coluna: nome_civil, categoria: "nome civil completo"}
    - {coluna: cpf, categoria: "CPF do deputado (vazio na versão de 2026-12-09)"}
    - {coluna: data_nascimento, categoria: "data de nascimento"}
    - {coluna: data_falecimento, categoria: "data de falecimento"}
    - {coluna: sexo, categoria: "sexo"}
    - {coluna: sigla_uf_nascimento, categoria: "UF de nascimento"}
    - {coluna: nome_municipio_nascimento, categoria: "município de nascimento"}
    - {coluna: url_rede_social, categoria: "redes sociais do deputado"}
    - {coluna: url_website, categoria: "site do deputado"}
  eras: []
  revisado_em: 2026-12-17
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
| Chave | `url_api` |
| Colunas | 13 |
| Unidades de medida | — |
| Dados pessoais | `nome_parlamentar` (nome parlamentar); `nome_civil` (nome civil completo); `cpf` (CPF do deputado (vazio na versão de 2026-12-09)); `data_nascimento` (data de nascimento); `data_falecimento` (data de falecimento); `sexo` (sexo); `sigla_uf_nascimento` (UF de nascimento); `nome_municipio_nascimento` (município de nascimento); `url_rede_social` (redes sociais do deputado); `url_website` (site do deputado) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/deputados/csv/deputados.csv`.
- **No bruto:** `deputados@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 7.890 linhas e 7.890 `url_api` distintos em 2026-12-09.
- `cpf` vem vazio em todas as linhas nesta versão. O conteúdo anterior do arquivo, com CPF, fica no bruto (as versões não são apagadas).
- `data_nascimento` vazia em 884 linhas; datas desde 1753.
- O código do deputado (`id`) não é coluna: está no fim de `url_api` (`.../deputados/<id>`).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) do deputado; o final do endereço é o código do deputado. | — | — |
| `nome_parlamentar` | `nome` | texto | Nome parlamentar (de urna) do deputado, como a Câmara o publica, com a caixa original. | — | — |
| `codigo_legislatura_inicial` | `idLegislaturaInicial` | texto | Número da primeira legislatura em que o deputado exerceu mandato. | — | — |
| `codigo_legislatura_final` | `idLegislaturaFinal` | texto | Número da última legislatura em que o deputado exerceu mandato. | — | — |
| `nome_civil` | `nomeCivil` | texto | Nome civil completo do deputado. | — | — |
| `cpf` | `cpf` | texto | CPF do deputado, como a fonte publica; vazio em todas as linhas da versão de 2026-12-09 em diante (versões anteriores do arquivo, com CPF, ficam no bruto). | — | — |
| `sexo` | `siglaSexo` | texto | Sexo do deputado: M (masculino) ou F (feminino). | — | — |
| `url_rede_social` | `urlRedeSocial` | texto | Endereços das redes sociais do deputado; quando há mais de um, vêm no mesmo texto separados por vírgula. | — | — |
| `url_website` | `urlWebsite` | texto | Endereço do site do deputado, texto livre; pode vir com texto antes da URL ou ser um endereço inválido. | — | — |
| `data_nascimento` | `dataNascimento` | data | Data de nascimento do deputado. | — | — |
| `data_falecimento` | `dataFalecimento` | data | Data de falecimento do deputado; vazia quando está vivo. | — | — |
| `sigla_uf_nascimento` | `ufNascimento` | texto | Sigla da unidade da federação de nascimento do deputado (AC a TO). | — | — |
| `nome_municipio_nascimento` | `municipioNascimento` | texto | Nome do município de nascimento do deputado. | — | — |

## No lake

- Dataset `camara/deputados`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/deputados.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data_nascimento`, `data_falecimento`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente, então cada ano guarda a última versão que a coleta viu nele.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Dado pessoal publicado como está.** Nome civil, data de nascimento, falecimento, sexo, naturalidade e CPF (quando preenchido) seguem como a fonte os publica.
- **CPF vazio.** Em 2026-12-09 todas as linhas têm `cpf` vazio; o CPF do deputado aparece, para quem tem cota, na coluna `cpf` de `cota-parlamentar`.
- **`nome_parlamentar` não é único** (7.551 nomes para 7.890 deputados): junte por `url_api`.
- **Instantâneo.** Cada arquivo é o cadastro do dia; mudanças de nome ou de redes sociais substituem o valor anterior na partição do ano.
- Conferido em 2026-12-09 com o fetcher 0.1.0 (7.890 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

dep = pl.read_parquet("lake/camara/deputados/**/*.parquet", hive_partitioning=True)
por_uf = (
    dep.filter(pl.col("codigo_legislatura_final") == "57")
    .group_by("sigla_uf_nascimento")
    .len()
    .sort("len", descending=True)
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
