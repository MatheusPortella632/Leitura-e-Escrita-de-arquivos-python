# Leitura, Escrita de Arquivos, Banco de Dados e Consumo de API em Python

Repositório dedicado aos estudos práticos de persistência e integração de dados em Python, cobrindo arquivos de texto (`.txt`), planilhas (`.csv`), objetos estruturados (`.json`), banco de dados relacional (`sqlite3`) e consumo de APIs REST (`requests`).

## O que este projeto aborda

### 1. Arquivos de Texto (`.txt`)
- Escrita (`"w"`), adição (`"a"`) e leitura (`"r"`) com `encoding="utf-8"`.
- Leitura integral (`.read()`) e iteração otimizada linha por linha.

### 2. Arquivos CSV (`.csv`)
- Escrita de múltiplas linhas com `csv.writer` e `newline=""`.
- Leitura estruturada com `csv.reader` e acesso por coluna via `csv.DictReader`.

### 3. Arquivos JSON (`.json`)
- Serialização de dicionários Python com `json.dump()` utilizando `indent=4` e `ensure_ascii=False`.
- Desserialização e leitura de dados com `json.load()`.

### 4. Banco de Dados SQLite (`sqlite3`)
- Conexão segura com `dados.db` utilizando gerenciador de contexto (`with`).
- Criação segura de tabelas (`CREATE TABLE IF NOT EXISTS`), inserção parametrizada e consulta (`SELECT`).

### 5. Consumo de API REST (`requests`)
- Requisições `GET` para a API pública [Agify.io](https://agify.io "https://agify.io") com tratamento de exceções e `timeout`.
- Extração de campos do retorno JSON e armazenamento local em `dados_api.json`.

## Pré-requisitos

- **Python 3.x** instalado.
- Biblioteca **`requests`** (necessária apenas para o script de consumo de API).

## Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd Leitura-e-Escrita-de-arquivos-python
   ```
3. Instale a dependência para o script de API:
   ```bash
   pip install requests
   ```
4. Execute o script desejado no terminal:
   ```bash
   python nome_do_script.py
   ```

## Autor

Desenvolvido por **Matheus Portella** — [GitHub](https://github.com "https://github.com")
