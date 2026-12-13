# Changelog

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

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
