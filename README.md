# camara-fetcher

[![CI](https://github.com/Quantilica/camara-fetcher/actions/workflows/test.yml/badge.svg)](https://github.com/Quantilica/camara-fetcher/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

Coletor e conversor Lake Hive para dados abertos de **Câmara dos Deputados - Dados Abertos** (`camara`), parte do ecossistema [Quantilica](https://quantilica.com).

## Instalação

### Via CLI Quantilica (recomendado)

```bash
quantilica install camara
```

Para instalar com suporte à conversão Parquet Lake:

```bash
quantilica install camara --extra analysis
```

### Como biblioteca Python

```bash
uv add camara-fetcher --index https://index.quantilica.com/simple/
```

Com o extra de análise analítica:

```bash
uv add 'camara-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

### Verificar a procedência

Os wheels e sdists das releases têm atestação de build (SLSA, assinada pelo workflow de release deste repositório). Para conferir um arquivo baixado:

```bash
gh attestation verify <arquivo>.whl --repo Quantilica/camara-fetcher
```

## Uso via CLI

```bash
# Listar conjuntos disponíveis
quantilica camara list

# Verificar novos arquivos e frescor
quantilica camara check

# Sincronizar arquivos para o diretório local bruto
quantilica camara sync -o /data/camara

# Converter acervo bruto para o Universal Hive Parquet Lake
quantilica camara convert /data/camara /data/lake
```

## Licença

Distribuído sob licença MIT. Consulte [LICENSE](LICENSE) para mais detalhes.
