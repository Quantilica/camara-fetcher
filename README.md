# camara-fetcher

[![CI](https://github.com/Quantilica/camara-fetcher/actions/workflows/test.yml/badge.svg)](https://github.com/Quantilica/camara-fetcher/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

Coletor e conversor Lake Hive dos dados abertos da **Câmara dos Deputados** (`camara`): proposições, votações, deputados, frentes parlamentares, órgãos e a cota parlamentar. Parte do ecossistema [Quantilica](https://quantilica.com).

A Câmara publica os dados em arquivos CSV (um por ano ou único) em `dadosabertos.camara.leg.br/arquivos` e a cota parlamentar em ZIP por ano em `www.camara.leg.br/cotas`. Todos são regerados toda noite; o pacote só guarda uma versão nova quando o dado mudou.

## Instalação

### Via CLI Quantilica (recomendado)

```bash
quantilica install camara
```

Para instalar com suporte à conversão para o Lake Hive (Parquet):

```bash
quantilica install camara --extra analysis
```

### Como biblioteca Python

```bash
uv add camara-fetcher --index https://index.quantilica.com/simple/
uv add 'camara-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

### Verificar a procedência

Os wheels e sdists das releases têm atestação de build (SLSA, assinada pelo workflow de release deste repositório). Para conferir um arquivo baixado:

```bash
gh attestation verify <arquivo>.whl --repo Quantilica/camara-fetcher
```

## Datasets

| Dataset | Conteúdo | Desde |
|---|---|---|
| `proposicoes`, `proposicoes-autores`, `proposicoes-temas` | Proposições, seus autores e seus temas | 1934, 1934, 1945 |
| `votacoes`, `votacoes-votos`, `votacoes-orientacoes`, `votacoes-objetos`, `votacoes-proposicoes` | Votações, votos nominais, orientações de bancada e as proposições votadas e afetadas | 1984, 2001, 2003, 1984, 1984 |
| `cota-parlamentar` | Documentos de despesa da cota parlamentar (CEAP) | 2008 |
| `deputados`, `deputados-ocupacoes`, `deputados-profissoes` | Cadastro, ocupações e profissões dos deputados | arquivo único |
| `frentes`, `frentes-deputados` | Frentes parlamentares e seus membros | arquivo único |
| `orgaos`, `orgaos-deputados` | Órgãos e sua composição por legislatura | 51ª legislatura |
| `legislaturas` | As legislaturas | arquivo único |

A documentação de cada dataset (variáveis, cuidados de uso, exemplos) está em [`docs/`](docs/README.md). O comando `list` mostra também os arquivos da fonte que o pacote ainda não coleta (eventos, licitações, grupos e outros).

## Uso via CLI

```bash
# Catálogo completo, com o que baixa e o que não baixa
quantilica camara list

# Verificar o que mudou na fonte, sem baixar
quantilica camara check

# Baixar (de 2019 em diante e os arquivos únicos)
quantilica camara sync -o /data/camara

# Baixar os anos anteriores a 2019
quantilica camara sync historico -o /data/camara

# Só uma família (proposicoes baixa as três tabelas)
quantilica camara sync proposicoes votacoes -o /data/camara

# Converter o bruto para o Lake Hive (Parquet particionado por ano)
quantilica camara convert -i /data/camara -o /data/lake
```

## Como o pacote trata a regeração diária

- Depois de cada download, o conteúdo normalizado do arquivo (sem BOM, sem diferença de quebra de linha, dentro do ZIP) é comparado com o da versão anterior. Se o dado é o mesmo, o arquivo novo é descartado e o lake não reconverte nada (`skipped`).
- O ano corrente e os arquivos únicos são baixados todo dia. Ano fechado com o mesmo tamanho na fonte só é conferido de novo a cada 30 dias.
- O ritmo é de uma requisição por segundo por host, com pausa do host inteiro depois de um 429.

## Dados pessoais

Os arquivos trazem dados pessoais que a própria Câmara publica (CPF e nome civil de deputados, fornecedores pessoa física e passageiros na cota parlamentar). O pacote os espelha sem alterar; as páginas de cada dataset listam as colunas.

## Licença

Distribuído sob licença MIT. Consulte [LICENSE](LICENSE) para mais detalhes. Os dados são publicados pela Câmara dos Deputados.
