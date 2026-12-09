---
dataset:
  id: cota-parlamentar
  fonte: camara
  titulo: "Cota para o exercício da atividade parlamentar (CEAP)"
  resumo: "Uma linha por documento de despesa reembolsado pela cota parlamentar, com o fornecedor, o valor e o deputado."
  orgao: Câmara dos Deputados
  pagina_oficial: https://www.camara.leg.br/transparencia/gastos-parlamentares
  licenca: "A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09)"
  periodicidade: "diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda"
  cobertura: {inicio: "2008", fim: em-curso}
  unidade: "um documento de despesa da cota"
  granularidade: {espacial: "deputado (partido e UF)", temporal: "mês de competência"}
  formato_bruto: "ZIP com um CSV (UTF-8 com BOM, ponto e vírgula, todos os campos entre aspas)"
  lake: {estado: convertido, particoes: [ano], chave: [idedocumento], colunas: 32}
  unidades_de_medida:
    vlrdocumento: "R$"
    vlrglosa: "R$"
    vlrliquido: "R$"
    vlrrestituicao: "R$"
  dados_pessoais:
    - {coluna: txnomeparlamentar, categoria: "nome parlamentar do titular da cota"}
    - {coluna: cpf, categoria: "CPF do deputado titular"}
    - {coluna: txtfornecedor, categoria: "nome do fornecedor (pessoa física, quando é o caso)"}
    - {coluna: txtcnpjcpf, categoria: "CPF do fornecedor pessoa física (cerca de 0,9% das linhas de 2022)"}
    - {coluna: txtpassageiro, categoria: "nome do passageiro nas passagens aéreas"}
    - {coluna: txttrecho, categoria: "trecho da viagem, associado ao passageiro"}
  eras: []
  revisado_em: 2026-12-09
  versao_fetcher: 0.1.0
---

# Cota para o exercício da atividade parlamentar (CEAP)

## Resumo

Despesas pagas com a cota parlamentar desde 2008, publicadas pela Câmara em um ZIP por ano com um CSV de 32 colunas. Traz o titular, a subcota (categoria), o fornecedor, o documento e os valores.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `camara/cota-parlamentar` |
| Órgão | Câmara dos Deputados |
| Página oficial | https://www.camara.leg.br/transparencia/gastos-parlamentares |
| Licença | A página de dados abertos não declara licença nem termos de uso; os dados são públicos pela Lei 12.527/2011 (LAI) e o Decreto 8.777/2016 (conferido em 2026-12-09) |
| Periodicidade | diária: a fonte regera o arquivo toda noite; o conteúdo só muda quando o dado muda |
| Cobertura | 2008 a em-curso |
| Unidade (uma linha) | um documento de despesa da cota |
| Granularidade | espacial: deputado (partido e UF); temporal: mês de competência |
| Formato bruto | ZIP com um CSV (UTF-8 com BOM, ponto e vírgula, todos os campos entre aspas) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `idedocumento` |
| Colunas | 32 |
| Unidades de medida | `vlrdocumento`: R$; `vlrglosa`: R$; `vlrliquido`: R$; `vlrrestituicao`: R$ |
| Dados pessoais | `txnomeparlamentar` (nome parlamentar do titular da cota); `cpf` (CPF do deputado titular); `txtfornecedor` (nome do fornecedor (pessoa física, quando é o caso)); `txtcnpjcpf` (CPF do fornecedor pessoa física (cerca de 0,9% das linhas de 2022)); `txtpassageiro` (nome do passageiro nas passagens aéreas); `txttrecho` (trecho da viagem, associado ao passageiro) |
| Eras | nenhuma |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://www.camara.leg.br/cotas/Ano-<AAAA>.csv.zip`.
- **No bruto:** `cota-parlamentar_<AAAA>@<AAAAMMDD>.zip`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; 2008 a 2018 ficam no grupo `historico`.

## Conteúdo

- Um ZIP por ano em `www.camara.leg.br/cotas/Ano-<AAAA>.csv.zip`, de 2008 a 2026 (o de 2008 tem 445 linhas; o de 2022, 209.557).
- As 32 colunas são as mesmas nos anos conferidos (2008, 2012, 2016, 2019, 2022 e 2026).
- `datemissao` pode cair fora do ano de competência (em 2022: 160 linhas de 2021 e 1.003 de 2023) e está vazia em 6.440 linhas.
- `vlrdocumento` e `vlrliquido` são negativos em estornos (3.149 linhas em 2022).
- Passagens aéreas trazem `txtpassageiro` (55.507 linhas em 2022) e `txttrecho` (55.312).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Todas as colunas ficam como texto no lake; o campo vazio vira nulo. A coluna "Na fonte" mostra o cabeçalho do CSV; o lake grava o nome em minúsculas e sem símbolos.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `txnomeparlamentar` | `txNomeParlamentar` | texto | Nome parlamentar do titular da cota | texto; também liderança (`LID.GOV-CD`) | todo |
| `cpf` | `cpf` | texto | CPF do deputado titular, 11 dígitos sem pontuação; vazio em 627 linhas de 2022 | texto, preserva zeros | todo |
| `idecadastro` | `ideCadastro` | texto | Código do deputado no cadastro da Câmara | inteiro como texto | todo |
| `nucarteiraparlamentar` | `nuCarteiraParlamentar` | texto | Número da carteira parlamentar | inteiro como texto | todo |
| `nulegislatura` | `nuLegislatura` | texto | Ano de início da legislatura do mandato | AAAA (2007, 2019...) | todo |
| `sguf` | `sgUF` | texto | UF do deputado; `NA` para liderança | AC...TO, NA | todo |
| `sgpartido` | `sgPartido` | texto | Partido do deputado | texto | todo |
| `codlegislatura` | `codLegislatura` | texto | Número da legislatura | inteiro como texto (53, 56, 57...) | todo |
| `numsubcota` | `numSubCota` | texto | Código da subcota (categoria da despesa) | inteiro como texto (24 valores em 2022) | todo |
| `txtdescricao` | `txtDescricao` | texto | Descrição da subcota | texto | todo |
| `numespecificacaosubcota` | `numEspecificacaoSubCota` | texto | Código da especificação da subcota | 0 a 4 | todo |
| `txtdescricaoespecificacao` | `txtDescricaoEspecificacao` | texto | Especificação (veículos, aeronaves, embarcações) | texto | todo |
| `txtfornecedor` | `txtFornecedor` | texto | Nome ou razão social do fornecedor | texto | todo |
| `txtcnpjcpf` | `txtCNPJCPF` | texto | CNPJ do fornecedor ou, se pessoa física, o CPF; CNPJ no formato `999.999.999/9999-9`, CPF como `999.999.999/99  -` | texto, preserva zeros | todo |
| `txtnumero` | `txtNumero` | texto | Número do documento fiscal | texto livre (letras e símbolos aparecem) | todo |
| `indtipodocumento` | `indTipoDocumento` | texto | Tipo do documento | 0 nota fiscal, 1 recibo, 2 despesa no exterior, 3 e 4 outros (Câmara) | todo |
| `datemissao` | `datEmissao` | texto | Data de emissão do documento; vazia em 6.440 linhas de 2022 | AAAA-MM-DDThh:mm:ss | todo |
| `vlrdocumento` | `vlrDocumento` | texto | Valor do documento | R$, ponto decimal; negativo em estornos | todo |
| `vlrglosa` | `vlrGlosa` | texto | Valor glosado (não reembolsado) | R$, ponto decimal | todo |
| `vlrliquido` | `vlrLiquido` | texto | Valor líquido reembolsado (documento menos glosa) | R$, ponto decimal; negativo em estornos | todo |
| `nummes` | `numMes` | texto | Mês de competência da despesa | 1 a 12 | todo |
| `numano` | `numAno` | texto | Ano de competência da despesa | AAAA | todo |
| `numparcela` | `numParcela` | texto | Número da parcela | inteiro como texto | todo |
| `txtpassageiro` | `txtPassageiro` | texto | Nome do passageiro, nas passagens aéreas | texto | todo |
| `txttrecho` | `txtTrecho` | texto | Trecho da passagem (siglas de aeroportos) | texto (`FOR/ BSB`) | todo |
| `numlote` | `numLote` | texto | Número do lote de pagamento | inteiro como texto | todo |
| `numressarcimento` | `numRessarcimento` | texto | Número do ressarcimento | inteiro como texto | todo |
| `datpagamentorestituicao` | `datPagamentoRestituicao` | texto | Data de pagamento da restituição, quando houve | AAAA-MM-DDThh:mm:ss | todo |
| `vlrrestituicao` | `vlrRestituicao` | texto | Valor restituído pelo deputado | R$, ponto decimal | todo |
| `nudeputadoid` | `nuDeputadoId` | texto | Código do deputado (o mesmo `id` da API de deputados) | inteiro como texto | todo |
| `idedocumento` | `ideDocumento` | texto | Identificador do documento | inteiro como texto | todo |
| `urldocumento` | `urlDocumento` | texto | Endereço do documento digitalizado; vazio em 80.908 linhas de 2022 | URL | todo |
| `ano` | nome do arquivo | inteiro | Ano do arquivo; é a partição | AAAA | todo |

## No lake

- Dataset `camara/cota-parlamentar`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- Nenhuma coluna é descartada nem tipada: o DuckDB lê tudo como texto (`all_varchar`) e o campo vazio vira nulo. Os nomes saem normalizados (minúsculas, sem acento, `_` no lugar de símbolos).
- Todas as colunas ficam como texto: `cpf`, `txtcnpjcpf` e `txtnumero` mantêm zeros à esquerda e pontuação; os valores têm ponto decimal e vêm como texto (`1148.7`).
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Dado pessoal publicado como está.** `cpf` (11 dígitos do deputado), `txtpassageiro` (nome) e o CPF do fornecedor pessoa física em `txtcnpjcpf` seguem como a Câmara os publica; o fetcher e o lake espelham tudo.
- **`txtcnpjcpf` mistura CNPJ e CPF** com máscaras diferentes (`999.999.999/9999-9` para CNPJ e `999.999.999/99  -` com dois espaços para CPF). Separe pelo padrão antes de juntar com cadastros.
- **Valores negativos** são estornos e glosas; somar `vlrliquido` sem filtrar mistura os dois.
- **Liderança** (`LID.GOV-CD`, `sguf` = `NA`) usa a cota da liderança, sem partido nem CPF.
- **Documento sem arquivo.** `urldocumento` vem vazio em 80.908 de 209.557 linhas de 2022.
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos ZIPs de 2008 (445 linhas) e 2022 (209.557 linhas, lake = bruto).

## Exemplos

```python
import polars as pl

cota = pl.scan_parquet(
    "lake/camara/cota-parlamentar/**/*.parquet", hive_partitioning=True
)
gasto = (
    cota.filter(pl.col("ano") == 2022)
    .with_columns(pl.col("vlrliquido").cast(pl.Float64))
    .group_by("txtdescricao")
    .agg(pl.col("vlrliquido").sum().alias("reais"))
    .sort("reais", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
