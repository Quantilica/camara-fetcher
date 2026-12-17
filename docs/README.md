# Câmara dos Deputados — dados abertos (`camara`)

O `camara-fetcher` coleta os arquivos de dados abertos da Câmara dos Deputados e os converte para o lake em Parquet, particionado por ano. A Câmara publica 32 padrões de arquivo CSV (um por ano ou único) e, em outro endereço, a cota parlamentar em ZIP por ano; este pacote cobre 17 deles na primeira versão, e o catálogo (`quantilica camara list`) mostra todos, com o que ainda não é coletado marcado.

| Dataset | O que é | Arquivo na fonte | Desde | Página |
|---|---|---|---|---|
| `proposicoes` | Proposições legislativas: tipo, número, ementa, datas e último andamento | `proposicoes-<AAAA>.csv` | 1934 | [proposicoes](datasets/proposicoes.md) |
| `proposicoes-autores` | Autores de cada proposição | `proposicoesAutores-<AAAA>.csv` | 1934 | [proposicoes-autores](datasets/proposicoes-autores.md) |
| `proposicoes-temas` | Temas atribuídos a cada proposição | `proposicoesTemas-<AAAA>.csv` | 1945 | [proposicoes-temas](datasets/proposicoes-temas.md) |
| `votacoes` | Votações no Plenário e nas comissões, com resultado e contagem | `votacoes-<AAAA>.csv` | 1984 | [votacoes](datasets/votacoes.md) |
| `votacoes-votos` | Voto de cada deputado nas votações nominais | `votacoesVotos-<AAAA>.csv` | 2001 | [votacoes-votos](datasets/votacoes-votos.md) |
| `votacoes-orientacoes` | Orientação das bancadas em cada votação | `votacoesOrientacoes-<AAAA>.csv` | 2003 | [votacoes-orientacoes](datasets/votacoes-orientacoes.md) |
| `votacoes-objetos` | Proposições que foram objeto de cada votação | `votacoesObjetos-<AAAA>.csv` | 1984 | [votacoes-objetos](datasets/votacoes-objetos.md) |
| `votacoes-proposicoes` | Proposições afetadas por cada votação | `votacoesProposicoes-<AAAA>.csv` | 1984 | [votacoes-proposicoes](datasets/votacoes-proposicoes.md) |
| `cota-parlamentar` | Documentos de despesa da cota parlamentar (CEAP) | `Ano-<AAAA>.csv.zip` (outro endereço) | 2008 | [cota-parlamentar](datasets/cota-parlamentar.md) |
| `deputados` | Cadastro dos deputados | `deputados.csv` | 1826 | [deputados](datasets/deputados.md) |
| `deputados-ocupacoes` | Ocupações anteriores dos deputados | `deputadosOcupacoes.csv` | 1826 | [deputados-ocupacoes](datasets/deputados-ocupacoes.md) |
| `deputados-profissoes` | Profissões dos deputados | `deputadosProfissoes.csv` | 1826 | [deputados-profissoes](datasets/deputados-profissoes.md) |
| `frentes` | Frentes parlamentares | `frentes.csv` | 2003 | [frentes](datasets/frentes.md) |
| `frentes-deputados` | Membros das frentes parlamentares | `frentesDeputados.csv` | 2003 | [frentes-deputados](datasets/frentes-deputados.md) |
| `orgaos` | Órgãos da Câmara | `orgaos.csv` | 1999 | [orgaos](datasets/orgaos.md) |
| `orgaos-deputados` | Membros dos órgãos, por legislatura | `orgaosDeputados-L<N>.csv` | 51ª legislatura (1999) | [orgaos-deputados](datasets/orgaos-deputados.md) |
| `legislaturas` | Legislaturas | `legislaturas.csv` | 1826 | [legislaturas](datasets/legislaturas.md) |

## Como a Câmara publica

- **Arquivos:** `https://dadosabertos.camara.leg.br/arquivos/<arquivo>/csv/<arquivo>[-<AAAA>].csv`. A listagem do diretório responde 403; os 32 padrões estão na página do Swagger da API. Em 2026-12-09 todos os conferidos eram CSV UTF-8 com BOM, separador `;` e todos os campos entre aspas.
- **Cota parlamentar:** `https://www.camara.leg.br/cotas/Ano-<AAAA>.csv.zip`, de 2008 a 2026, um CSV de 32 colunas dentro do ZIP.
- **Regeração diária.** Todos os arquivos são regerados toda noite: `Last-Modified` do dia até em `proposicoes-1990.csv`, ETag no formato `mtime-tamanho`. O dado não muda por isso; o fetcher compara o conteúdo e só guarda uma versão nova quando o dado mudou.
- **Ritmo.** Os dois hosts mandam `Retry-After: 30` em toda resposta. O fetcher pede no máximo uma requisição por segundo a cada host e, diante de um 429 (mesmo com corpo HTML), pausa o host inteiro.
- **Último andamento do dia.** O arquivo de cada ano reúne as proposições e votações *daquele* ano, mas as colunas de último andamento das proposições refletem o dia da geração, mesmo nos anos antigos.

## O que o pacote baixa

- `quantilica camara sync`: de 2019 em diante e os arquivos únicos (17 datasets).
- `quantilica camara sync historico`: os anos anteriores a 2019 desses datasets.
- Fora da primeira versão (aparecem no `list`, sem baixar): eventos, licitações, grupos, funcionários, mesas das legislaturas e TECAD.

## Quebras que valem para o conjunto

- Nenhuma quebra de layout foi encontrada: o cabeçalho de cada família é o mesmo em todos os anos conferidos em 2026-12-09 (proposições de 1934 a 2024, votações de 1984 a 2024, a cota em 2008, 2012, 2016, 2019, 2022 e 2026 e as legislaturas 51, 54, 56, 57 e 58).
- A 58ª legislatura (2027-2031) já existe na fonte desde a eleição de 2026.
- Dados pessoais (CPF e nome civil de deputado, fornecedor pessoa física e passageiro na cota) seguem como a Câmara os publica; cada página de dataset lista as colunas.
- No lake as colunas chegam tipadas, com nomes descritivos em português: datas como `date`, instantes como `timestamp` sem fuso (horário de Brasília da fonte), contagens como `int32`, valores em reais da cota como `decimal` e indicadores `0`/`1` como lógicos; códigos, endereços e textos ficam `string`. O dicionário de cada coluna (nome na fonte, tipo, descrição e unidade) está na tabela Variáveis de cada página e deriva do contrato de colunas do fetcher.
