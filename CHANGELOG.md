# Changelog

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.2.2] - 2027-01-01

### Alterado

- A conversão para o lake (`SpecLakeConverter`) passa a vir do `quantilica-analytics`; o que chega ao lake não muda. O extra `analysis` passa a exigir `quantilica-analytics>=0.32.0`. Um arquivo de outro formato posto à mão na pasta de um dataset (nem CSV nem ZIP) também passa a ser considerado pela conversão.

## [0.2.1] - 2026-12-29

### Alterado

- **O que era cópia local passa a vir do `quantilica-core` e do `quantilica-analytics`.** `cli.py` usa `load_host_app`/`standalone_main`; o `convert` do plugin vem de `lazy_lake_convert`; `contrato()` e a mensagem de erro em uma linha usam `load_packaged_contract` e `one_line` do `quantilica-analytics`; os quatro testes de molde (identidade, CLI autônoma, `convert` sem o extra e documentação) viram uma classe de `quantilica.core.testing`. Nenhum comportamento muda; a CLI autônoma deixa de alterar `sys.argv`. Os pisos sobem para `quantilica-core>=0.40.0` e `quantilica-analytics>=0.25.0`.

## [0.2.0] - 2026-12-28

### Adicionado

- **Contrato de colunas por dataset** (`src/camara_fetcher/contratos/<dataset_id>.columns.toml`, empacotado com o fetcher e lido por `camara_fetcher.lake.contrato()`): nomes descritivos, nome na fonte, tipo, formato, descrição e unidade de cada coluna dos 17 datasets. A tabela Variáveis das páginas em `docs/datasets/` passa a derivar dele.

### Alterado

- **BREAKING (para quem lê o lake): o Parquet passa a ser tipado e os nomes das colunas mudam** (`contract_version` 2, `quantilica.schema_version` 2). Datas viram `date`, instantes viram `timestamp` (sem fuso), contagens viram `int32`, os valores em reais da cota viram `decimal` e os indicadores `0`/`1` viram lógicos; códigos, endereços e textos continuam `string`. Exemplos de nomes: `idorgao` → `codigo_orgao`, `uriorgao` → `url_api_orgao`, `votossim` → `quantidade_votos_sim`, `aprovacao` → `foi_aprovada`, `vlrliquido` → `valor_liquido`, `txtcnpjcpf` → `cnpj_cpf_fornecedor`, `datanascimento` → `data_nascimento`. A coluna `ano` das proposições (que o lake gravava como `ano_dado`) passa a se chamar `ano_proposicao`, e `numano` da cota, igual à partição, deixa de ser gravada. Um lake gerado por versões anteriores precisa ser reconstruído (`convert --force` não basta: misturaria colunas antigas e novas).
- Uma coluna do CSV que o contrato não declara faz a conversão do arquivo falhar, com o nome da coluna na mensagem; antes ela era gravada como texto.
- O extra `analysis` passa a depender de um `quantilica-analytics` (e de um `quantilica-core`) com contrato de colunas tipado (`DataContract.from_toml`, `DatasetSpec(contract=)`, `SCHEMA_VERSION`): os pisos são `quantilica-analytics>=0.22.1` (era 0.18.1) e `quantilica-core>=0.36.0` (era 0.30.0).
- A mensagem de erro de conversão de um arquivo passa a ter todas as linhas do erro do motor (antes, só a primeira), para que a coluna que falhou apareça.
- Os dados de teste em `tests/fixtures/` passam a ter valores no formato real (datas, números, indicadores), em vez de texto de preenchimento.
- `ano_inicio` e `ano_fim` (ocupações dos deputados) ficam como texto, porque a fonte mistura ano com anotações (`1979e1983`); as datas dos órgãos ficam como `timestamp`, porque a fonte publica `AAAA-MM-DDT00:00:00`.
- `valor_documento` da cota parlamentar é `decimal(18,6)`: a fonte traz de 4 a 6 casas decimais em documentos de 2013 a 2015. A descrição da data de emissão diz que a hora só é real a partir de 2019.
- O índice próprio do pacote passa a vir antes do PyPI na resolução do `uv`: o que o índice hospeda vem só dele (um homônimo registrado no PyPI não é escolhido) e o que ele não hospeda cai no PyPI.
- Publicação: a tag precisa ser a versão do `pyproject.toml` e a suíte (matriz completa, `pyright` bloqueante) tem de passar antes de compilar e publicar.
- CI: o push e o PR rodam Python 3.12 e 3.14 (a matriz completa, com o 3.13, fica na tag e no agendamento) e o `pyright` passa a reprovar; o `ruff` ganha teto de complexidade (o código que já passava do limite fica listado e a lista só diminui); os hooks de `pre-commit` e `pre-push` usam o `ruff` já instalado, sem `uv run`.
- README e `docs/README.md` descrevem o Parquet tipado e o contrato de colunas.

### Corrigido

- O exemplo de `orgaos-deputados` filtrava a partição `legislatura` como texto; ela é lida como número.

## [0.1.1] - 2026-12-13

### Corrigido

- `convert` sem o extra `analysis` sai com código 1 e a instrução de instalação, sem traceback: a falta do extra volta a ser `ImportError`, que o `convert` do SDK trata.

## [0.1.0] - 2026-12-09

### Adicionado

- Versão inicial do pacote `camara-fetcher` (`quantilica camara`).
- Catálogo dos 32 padrões de arquivo CSV de `dadosabertos.camara.leg.br/arquivos` e da cota parlamentar (`www.camara.leg.br/cotas`), com o que é coletado marcado em `download` e `download_note`.
- `sync` baixa de 2019 em diante e os arquivos únicos; `sync historico` baixa os anos anteriores.
- Detector de regeração: depois do download, o conteúdo normalizado (sem BOM, sem diferença de quebra de linha, dentro do ZIP da cota) é comparado com o da versão anterior; arquivo regerado sem mudança de dado é descartado e o lake o pula (`skipped`).
- `check` não faz requisição para arquivo conferido há menos de 20 horas e não rebaixa ano fechado com o mesmo tamanho antes de 30 dias.
- Cliente HTTP do SDK com uma requisição por segundo por host, no máximo duas transferências simultâneas e pausa do host inteiro depois de um 429 (inclusive com corpo HTML).
- Conversor para o Lake Hive com 17 datasets: `proposicoes`, `proposicoes-autores`, `proposicoes-temas`, `votacoes`, `votacoes-votos`, `votacoes-orientacoes`, `votacoes-objetos`, `votacoes-proposicoes`, `cota-parlamentar`, `deputados`, `deputados-ocupacoes`, `deputados-profissoes`, `frentes`, `frentes-deputados`, `orgaos`, `orgaos-deputados` e `legislaturas`, todos com partição `ano`. O conversor não descarta nem altera colunas e expõe `inventory()`.
- Documentação dos dados em `docs/`: página da fonte e uma página por dataset, com dicionário de variáveis, cuidados de uso e exemplos.
- Teste da saída do `convert` sem o extra `analysis`.
- Teste que percorre o catálogo inteiro e confere que grupo, pasta do bruto, dataset do lake e prefixo do arquivo coincidem, que os ids seguem a gramática e que `historico` é só um nome de grupo da CLI (os anos anteriores a 2019), nunca uma pasta.
