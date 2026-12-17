---
dataset:
  id: frentes
  fonte: camara
  titulo: "Frentes parlamentares"
  resumo: "Uma linha por frente parlamentar, com título, criação, legislatura e coordenador."
  orgao: Câmara dos Deputados
  pagina_oficial: https://dadosabertos.camara.leg.br/swagger/api.html
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2003", fim: em-curso}
  unidade: "uma frente parlamentar"
  granularidade: {espacial: "nacional", temporal: "data de criação"}
  formato_bruto: "CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas"
  lake: {estado: convertido, particoes: [ano], chave: [codigo_frente], colunas: 20}
  dados_pessoais:
    - {coluna: nome_coordenador, categoria: "nome parlamentar do coordenador"}
    - {coluna: codigo_deputado_coordenador, categoria: "código do deputado coordenador"}
    - {coluna: telefone, categoria: "telefone de contato da frente"}
  eras: []
  revisado_em: 2026-12-17
  versao_fetcher: 0.1.0
---

# Frentes parlamentares

## Resumo

Frentes parlamentares registradas na Câmara desde a 52ª legislatura. Os membros estão em `frentes-deputados`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/frentes` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://dadosabertos.camara.leg.br/swagger/api.html |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2003 a em-curso |
| Unidade (uma linha) | uma frente parlamentar |
| Granularidade | espacial: nacional; temporal: data de criação |
| Formato bruto | CSV UTF-8 com BOM, separador ponto e vírgula, todos os campos entre aspas, linhas terminadas em LF; textos longos têm quebra de linha dentro das aspas |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `codigo_frente` |
| Colunas | 20 |
| Unidades de medida | — |
| Dados pessoais | `nome_coordenador` (nome parlamentar do coordenador); `codigo_deputado_coordenador` (código do deputado coordenador); `telefone` (telefone de contato da frente) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/frentes/csv/frentes.csv`.
- **No bruto:** `frentes@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 1.443 frentes (1.443 `codigo_frente`) em 2026-12-09, das legislaturas 52 a 57.
- Vazias em todas as linhas: `email`, `palavras_chave`, `codigo_situacao` e `url_website`.
- `descricao_situacao` traz o histórico do registro (requerimentos, atas), com várias linhas de texto; não é um código de situação.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_frente` | `id` | texto | Código da frente parlamentar na API da Câmara. | — | — |
| `url_api` | `uri` | texto | Endereço da API de dados abertos da Câmara (v2) da frente. | — | — |
| `nome_frente` | `titulo` | texto | Nome da frente parlamentar. | — | — |
| `data_criacao` | `dataCriacao` | data | Data de criação da frente. | — | — |
| `codigo_legislatura` | `idLegislatura` | texto | Número da legislatura em que a frente foi criada ou registrada. | — | — |
| `telefone` | `telefone` | texto | Telefone de contato da frente, texto livre (formatos variados). | — | — |
| `email` | `email` | texto | Correio eletrônico de contato da frente; vazio em todas as linhas de 2026-12-09. | — | — |
| `palavras_chave` | `keywords` | texto | Palavras-chave da frente, em texto; vazio em todas as linhas de 2026-12-09. | — | — |
| `codigo_situacao` | `idSituacao` | texto | Código da situação da frente; vazio em todas as linhas de 2026-12-09. | — | — |
| `descricao_situacao` | `situacao` | texto | Histórico da situação do registro da frente: texto longo, com várias linhas (requerimentos, atas), não um código de situação. | — | — |
| `url_website` | `urlWebsite` | texto | Endereço do site da frente; vazio em todas as linhas de 2026-12-09. | — | — |
| `url_documento` | `urlDocumento` | texto | Endereço do documento de criação da frente no site da Câmara; termina com aspas (defeito da fonte, em todas as linhas conferidas), que é preciso remover antes de usar o endereço. | — | — |
| `codigo_deputado_coordenador` | `coordenador_id` | texto | Código na API da Câmara do deputado coordenador da frente; 0 quando a frente não tem coordenador. | — | — |
| `url_api_coordenador` | `coordenador_uri` | texto | Endereço da API de dados abertos da Câmara (v2) do coordenador. | — | — |
| `nome_coordenador` | `coordenador_nome` | texto | Nome parlamentar do coordenador da frente. | — | — |
| `sigla_partido_coordenador` | `coordenador_siglaPartido` | texto | Sigla do partido do coordenador. | — | — |
| `url_api_partido_coordenador` | `coordenador_uriPartido` | texto | Endereço da API de dados abertos da Câmara (v2) do partido do coordenador. | — | — |
| `sigla_uf_coordenador` | `coordenador_siglaUf` | texto | Sigla da unidade da federação do coordenador. | — | — |
| `codigo_legislatura_coordenador` | `coordenador_idLegislatura` | texto | Número da legislatura em que o coordenador exerce mandato. | — | — |
| `url_foto_coordenador` | `coordenador_urlFoto` | texto | Endereço da foto do coordenador. | — | — |

## No lake

- Dataset `camara/frentes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/frentes.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: datas (`date`): `data_criacao`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`descricao_situacao` é texto longo com quebras de linha** (`\r\n`), não categoria.
- **`url_documento` termina com aspa** (`.../53249-integra.pdf"`) em todas as linhas conferidas: remova antes de usar o endereço.
- **`codigo_deputado_coordenador` vale `0`** quando não há coordenador (234 linhas sem `url_api_coordenador`).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (1.443 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (o arquivo único vigente da fonte, lido por inteiro): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

fr = pl.read_parquet("lake/camara/frentes/**/*.parquet", hive_partitioning=True)
fr.group_by("codigo_legislatura").len().sort("codigo_legislatura")
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
