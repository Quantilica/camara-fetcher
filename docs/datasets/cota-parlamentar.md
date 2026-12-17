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
  lake: {estado: convertido, particoes: [ano], chave: [codigo_documento], colunas: 31}
  unidades_de_medida:
    ano_inicio_legislatura: "ano"
    valor_documento: "R$"
    valor_glosa: "R$"
    valor_liquido: "R$"
    mes: "mês"
    numero_parcela: "parcela"
    valor_restituicao: "R$"
  dados_pessoais:
    - {coluna: nome_parlamentar, categoria: "nome parlamentar do titular da cota"}
    - {coluna: cpf, categoria: "CPF do deputado titular"}
    - {coluna: nome_fornecedor, categoria: "nome do fornecedor (pessoa física, quando é o caso)"}
    - {coluna: cnpj_cpf_fornecedor, categoria: "CPF do fornecedor pessoa física (cerca de 0,9% das linhas de 2022)"}
    - {coluna: nome_passageiro, categoria: "nome do passageiro nas passagens aéreas"}
    - {coluna: trecho, categoria: "trecho da viagem, associado ao passageiro"}
  eras: []
  revisado_em: 2026-12-17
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
| Chave | `codigo_documento` |
| Colunas | 31 |
| Unidades de medida | `ano_inicio_legislatura`: ano; `valor_documento`: R$; `valor_glosa`: R$; `valor_liquido`: R$; `mes`: mês; `numero_parcela`: parcela; `valor_restituicao`: R$ |
| Dados pessoais | `nome_parlamentar` (nome parlamentar do titular da cota); `cpf` (CPF do deputado titular); `nome_fornecedor` (nome do fornecedor (pessoa física, quando é o caso)); `cnpj_cpf_fornecedor` (CPF do fornecedor pessoa física (cerca de 0,9% das linhas de 2022)); `nome_passageiro` (nome do passageiro nas passagens aéreas); `trecho` (trecho da viagem, associado ao passageiro) |
| Eras | nenhuma |
| Revisado em | 2026-12-17 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://www.camara.leg.br/cotas/Ano-<AAAA>.csv.zip`.
- **No bruto:** `cota-parlamentar_<AAAA>@<AAAAMMDD>.zip`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte.
- **Regeração noturna.** A Câmara regera todos os arquivos toda noite (`Last-Modified` do dia, ETag no formato `mtime-tamanho`). Depois de baixar, o fetcher compara o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP) com o da versão anterior: se o dado é o mesmo, descarta o arquivo novo e mantém a versão anterior; se mudou, guarda as duas lado a lado.
- **Frescor.** O ano corrente é baixado todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo depois de 30 dias.
- **Anos.** `sync` baixa de 2019 em diante; 2008 a 2018 ficam no grupo `historico`.

## Conteúdo

- Um ZIP por ano em `www.camara.leg.br/cotas/Ano-<AAAA>.csv.zip`, de 2008 a 2026 (o de 2008 tem 445 linhas; o de 2022, 209.557).
- As 32 colunas são as mesmas em todos os anos de 2008 a 2026 (os 19 ZIPs convertem com o mesmo contrato, conferido em 2026-12-17).
- `data_hora_emissao` pode cair fora do ano de competência (em 2022: 160 linhas de 2021 e 1.003 de 2023) e está vazia em 6.440 linhas.
- A hora de `data_hora_emissao` é `00:00:00` na maior parte das linhas; de 2019 em diante parte delas traz a hora real da emissão. `valor_documento` tem até seis casas decimais em parte das linhas de 2013 a 2015 (por exemplo `49.2888`); nos demais anos, e em `valor_glosa` e `valor_liquido`, são duas.
- `valor_documento` e `valor_liquido` são negativos em estornos (3.149 linhas em 2022).
- Passagens aéreas trazem `nome_passageiro` (55.507 linhas em 2022) e `trecho` (55.312).
- Cabeçalho idêntico em todos os anos amostrados (sem quebra de layout conferida em 2026-12-09).

## Variáveis

Tabela derivada do contrato de colunas do fetcher: a coluna "Na fonte" mostra o cabeçalho do CSV e "Coluna no lake" o nome gravado no Parquet.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_parlamentar` | `txNomeParlamentar` | texto | Nome parlamentar do deputado que fez a despesa; também traz a liderança (por exemplo LID.GOV-CD), que usa a cota sem partido nem CPF. | — | — |
| `cpf` | `cpf` | texto | CPF do deputado, 11 dígitos sem pontuação, como a fonte publicou até 2026-12-09; a versão de 2026-12-17 vem vazia em todas as linhas e versões anteriores do arquivo ficam no bruto. | — | — |
| `codigo_deputado` | `ideCadastro` | texto | Código do deputado no cadastro da Câmara (o mesmo da API); vazio em parte das linhas recentes. | — | — |
| `codigo_carteira_parlamentar` | `nuCarteiraParlamentar` | texto | Número da carteira parlamentar do deputado; vazio quando não consta. | — | — |
| `ano_inicio_legislatura` | `nuLegislatura` | inteiro | Ano de início da legislatura do mandato (por exemplo 2023 para a 57ª). | ano | — |
| `sigla_uf` | `sgUF` | texto | Sigla da unidade da federação do deputado; NA para a liderança. | — | — |
| `sigla_partido` | `sgPartido` | texto | Sigla do partido do deputado na época da despesa; vazia em parte das linhas recentes. | — | — |
| `codigo_legislatura` | `codLegislatura` | texto | Número da legislatura do mandato. | — | — |
| `codigo_subcota` | `numSubCota` | texto | Código da subcota (categoria da despesa) na tabela da Câmara. | — | — |
| `descricao_subcota` | `txtDescricao` | texto | Descrição da subcota (por exemplo Combustíveis e Lubrificantes). | — | — |
| `codigo_especificacao_subcota` | `numEspecificacaoSubCota` | texto | Código da especificação da subcota. | — | — |
| `descricao_especificacao_subcota` | `txtDescricaoEspecificacao` | texto | Descrição da especificação da subcota (por exemplo Veículos Automotores). | — | — |
| `nome_fornecedor` | `txtFornecedor` | texto | Nome do fornecedor, como informado na prestação de contas. | — | — |
| `cnpj_cpf_fornecedor` | `txtCNPJCPF` | texto | CNPJ do fornecedor ou, se pessoa física, o CPF, como a fonte publica: o CNPJ no formato 999.999.999/9999-9 e o CPF como 999.999.999/99  - (com dois espaços). Mistura os dois; separe pelo padrão antes de juntar com cadastros. | — | — |
| `numero_documento` | `txtNumero` | texto | Número do documento fiscal, texto livre (inclui S/N e variações). | — | — |
| `codigo_tipo_documento` | `indTipoDocumento` | texto | Código do tipo de documento fiscal: 0 nota fiscal, 1 recibo, 2 despesa no exterior, 3 e 4 outros (segundo a Câmara). | — | — |
| `data_hora_emissao` | `datEmissao` | data e hora | Data e hora de emissão do documento, sem fuso. A hora é 00:00:00 na maior parte das linhas (a fonte informa só o dia); a partir de 2019 parte das linhas traz a hora da emissão (notas fiscais eletrônicas). | — | — |
| `valor_documento` | `vlrDocumento` | decimal | Valor do documento, em reais; negativo em estornos. Tem duas casas decimais, exceto em parte das linhas de 2013 a 2015, que trazem até seis (por exemplo 49.2888). | R$ | — |
| `valor_glosa` | `vlrGlosa` | decimal | Valor glosado (não reembolsado) do documento, em reais. | R$ | — |
| `valor_liquido` | `vlrLiquido` | decimal | Valor líquido reembolsado (documento menos glosa), em reais; negativo em estornos. | R$ | — |
| `mes` | `numMes` | inteiro | Mês de competência da despesa (1 a 12). | mês | — |
| `ano` | `numAno` | inteiro | Ano de competência da despesa; é o mesmo valor da partição ano (o arquivo é por ano), por isso não é gravado dentro do Parquet. | ano | — |
| `numero_parcela` | `numParcela` | inteiro | Número da parcela do documento (0 quando não é parcelado). | parcela | — |
| `nome_passageiro` | `txtPassageiro` | texto | Nome do passageiro, nas despesas de passagem aérea; vários nomes vêm separados por ponto e vírgula. | — | — |
| `trecho` | `txtTrecho` | texto | Trecho da viagem, nas despesas de passagem aérea (siglas de aeroportos, por exemplo FOR/ BSB). | — | — |
| `codigo_lote` | `numLote` | texto | Número do lote de ressarcimento a que a despesa pertence. | — | — |
| `codigo_ressarcimento` | `numRessarcimento` | texto | Número do ressarcimento, quando a despesa foi restituída. | — | — |
| `data_hora_pagamento_restituicao` | `datPagamentoRestituicao` | data e hora | Data e hora do pagamento da restituição, sem fuso; vazia em todos os registros observados (2008 a 2026), por isso o formato AAAA-MM-DDThh:mm:ss, o mesmo da data de emissão, não foi conferido em dado real. | — | — |
| `valor_restituicao` | `vlrRestituicao` | decimal | Valor restituído pelo deputado, em reais; vazio em todos os registros observados (2008 a 2026), por isso o formato de duas casas com ponto decimal não foi conferido em dado real. | R$ | — |
| `codigo_deputado_cota` | `nuDeputadoId` | texto | Identificador do parlamentar no sistema da cota, diferente do código do cadastro. | — | — |
| `codigo_documento` | `ideDocumento` | texto | Identificador do documento no sistema da cota (0 em alguns registros). | — | — |
| `url_documento` | `urlDocumento` | texto | Endereço do documento (nota fiscal ou recibo) no site da Câmara. | — | — |

## No lake

- Dataset `camara/cota-parlamentar`, particionado por `ano`; um Parquet por arquivo bruto vigente.
- O Parquet é tipado pelo contrato de colunas do fetcher (`contratos/cota-parlamentar.columns.toml`), com nomes descritivos em português.
- Colunas que não são texto: instantes sem fuso, no horário de Brasília da fonte (`timestamp`): `data_hora_emissao`, `data_hora_pagamento_restituicao`; inteiros (`int32`): `ano_inicio_legislatura`, `mes`, `numero_parcela`; valores em reais (`decimal`): `valor_documento`, `valor_glosa`, `valor_liquido`, `valor_restituicao`.
- As demais colunas (códigos, endereços, nomes e textos livres) são `string`, sem tirar zeros à esquerda; o campo vazio vira nulo. Uma coluna nova na fonte faz a conversão do arquivo falhar até entrar no contrato.
- `ano` (o `numAno` da fonte) é igual à partição em todos os 19 anos e não é gravado no Parquet; `cpf`, `cnpj_cpf_fornecedor` e `numero_documento` são `string` e mantêm zeros à esquerda e pontuação como a fonte publica.
- O conversor lê só a versão vigente de cada arquivo (a de carimbo mais novo) e pula o que o lake já tem pelo sha256 do bruto.

## Cuidados de uso

- **Dado pessoal publicado como está.** `cpf` (vazio na versão de 2026-12-17, que antes trazia os 11 dígitos do deputado), `nome_passageiro` (nome) e o CPF do fornecedor pessoa física em `cnpj_cpf_fornecedor` seguem como a Câmara os publica; o fetcher e o lake espelham tudo.
- **`cnpj_cpf_fornecedor` mistura CNPJ e CPF** com máscaras diferentes (`999.999.999/9999-9` para CNPJ e `999.999.999/99  -` com dois espaços para CPF). Separe pelo padrão antes de juntar com cadastros.
- **Valores negativos** são estornos e glosas; somar `valor_liquido` sem filtrar mistura os dois.
- **Liderança** (`LID.GOV-CD`, `sigla_uf` = `NA`) usa a cota da liderança, sem partido nem CPF.
- **Documento sem arquivo.** `url_documento` vem vazio em 80.908 de 209.557 linhas de 2022.
- Conferido em 2026-12-09 com o fetcher 0.1.0, nos ZIPs de 2008 (445 linhas) e 2022 (209.557 linhas, lake = bruto).
- **Tipos e falhas.** O Parquet é tipado (veja a tabela Variáveis). Um valor fora do formato do contrato derruba a conversão do arquivo quando passa de 0,1% das linhas; abaixo disso vira nulo e a contagem fica no rodapé do Parquet (`quantilica.cast_nulls`).
- Conversão tipada conferida em 2026-12-17 contra os arquivos reais da fonte (19 arquivos anuais, de 2008 a 2026): nenhum valor falhou no cast.

## Exemplos

```python
import polars as pl

cota = pl.scan_parquet(
    "lake/camara/cota-parlamentar/**/*.parquet", hive_partitioning=True
)
gasto = (
    cota.filter(pl.col("ano") == 2022)
    .group_by("descricao_subcota")
    .agg(pl.col("valor_liquido").sum().alias("reais"))
    .sort("reais", descending=True)
    .collect()
)
```

## Referências

- API de dados abertos da Câmara (Swagger): https://dadosabertos.camara.leg.br/swagger/api.html
- Página de dados abertos: https://dadosabertos.camara.leg.br/
