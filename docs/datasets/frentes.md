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
  lake: {estado: convertido, particoes: [ano], chave: [id], colunas: 20}
  dados_pessoais:
    - {coluna: coordenador_nome, categoria: "nome parlamentar do coordenador"}
    - {coluna: coordenador_id, categoria: "código do deputado coordenador"}
    - {coluna: telefone, categoria: "telefone de contato da frente"}
  eras: []
  revisado_em: 2026-12-09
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
| Chave | `id` |
| Colunas | 20 |
| Unidades de medida | — |
| Dados pessoais | `coordenador_nome` (nome parlamentar do coordenador); `coordenador_id` (código do deputado coordenador); `telefone` (telefone de contato da frente) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://dadosabertos.camara.leg.br/arquivos/frentes/csv/frentes.csv`.
- **No bruto:** `frentes@<AAAAMMDD>.csv`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** Arquivo único: baixado todo dia.

## Conteúdo

- 1.443 frentes (1.443 `id`) em 2026-12-09, das legislaturas 52 a 57.
- Vazias em todas as linhas: `email`, `keywords`, `idsituacao` e `urlwebsite`.
- `situacao` traz o histórico do registro (requerimentos, atas), com várias linhas de texto; não é um código de situação.
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Código da frente parlamentar | inteiro como texto | todo |
| `uri` | `uri` | texto | Endereço da API v2 do recurso (uma linha por recurso; estável) | URL | todo |
| `titulo` | `titulo` | texto | Título da frente | texto | todo |
| `datacriacao` | `dataCriacao` | texto | Data de criação | AAAA-MM-DD | todo |
| `idlegislatura` | `idLegislatura` | texto | Legislatura de criação | inteiro como texto | todo |
| `telefone` | `telefone` | texto | Telefone de contato | texto livre | todo |
| `email` | `email` | texto | E-mail de contato | texto; vazio em todas as linhas de 2026-12-09 | todo |
| `keywords` | `keywords` | texto | Palavras-chave | texto; vazio em todas as linhas de 2026-12-09 | todo |
| `idsituacao` | `idSituacao` | texto | Código da situação | vazio em todas as linhas de 2026-12-09 | todo |
| `situacao` | `situacao` | texto | Histórico da situação do registro da frente (texto com várias linhas) | texto livre | todo |
| `urlwebsite` | `urlWebsite` | texto | Site da frente | URL; vazio em todas as linhas de 2026-12-09 | todo |
| `urldocumento` | `urlDocumento` | texto | Endereço do documento de criação; termina com `"` em todas as linhas conferidas | URL com aspa final | todo |
| `coordenador_id` | `coordenador_id` | texto | Código do deputado coordenador; `0` quando não há | inteiro como texto | todo |
| `coordenador_uri` | `coordenador_uri` | texto | Endereço da API v2 do coordenador | URL | todo |
| `coordenador_nome` | `coordenador_nome` | texto | Nome do coordenador | texto | todo |
| `coordenador_siglapartido` | `coordenador_siglaPartido` | texto | Partido do coordenador | texto | todo |
| `coordenador_uripartido` | `coordenador_uriPartido` | texto | Endereço do partido do coordenador | URL | todo |
| `coordenador_siglauf` | `coordenador_siglaUf` | texto | UF do coordenador | AC...TO | todo |
| `coordenador_idlegislatura` | `coordenador_idLegislatura` | texto | Legislatura do coordenador na frente | inteiro como texto | todo |
| `coordenador_urlfoto` | `coordenador_urlFoto` | texto | Foto do coordenador | URL | todo |
| `ano` | carimbo do nome do arquivo | inteiro | Ano da versão vigente do arquivo (`@AAAAMMDD`); é a partição | AAAA | todo |

## No lake

- Dataset `camara/frentes`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Arquivo único: `ano` é o ano do carimbo `@AAAAMMDD` da versão vigente.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **`situacao` é texto longo com quebras de linha** (`\r\n`), não categoria.
- **`urldocumento` termina com aspa** (`.../53249-integra.pdf"`) em todas as linhas conferidas: remova antes de usar o endereço.
- **`coordenador_id` vale `0`** quando não há coordenador (234 linhas sem `coordenador_uri`).
- Conferido em 2026-12-09 com o fetcher 0.1.0 (1.443 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

fr = pl.read_parquet("lake/camara/frentes/**/*.parquet", hive_partitioning=True)
fr.group_by("idlegislatura").len().sort("idlegislatura")
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
