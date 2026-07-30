# Desafio Técnico - Processamento em Lote

Este projeto lê um arquivo JSONL com dados de clubes de futebol e gera dois arquivos CSV:

- `clubs.csv`: um registro por clube.
- `players.csv`: um registro por jogador, associado ao clube de origem.

O processamento foi implementado pensando em arquivos grandes: a entrada é lida linha a linha e os CSVs são escritos incrementalmente.

## Requisitos

- Python 3.12 ou superior.

O projeto usa apenas bibliotecas da própria linguagem Python:

- `argparse`
- `csv`
- `json`
- `re`
- `datetime`
- `pathlib`

## Como executar

Execute o programa informando o caminho do arquivo JSONL de entrada como parâmetro:

```bash
python3 main.py "sample_clubes (3).jsonl"
```

Também é possível usar qualquer outro arquivo JSONL compatível com o formato esperado:

```bash
python3 main.py caminho/para/arquivo.jsonl
```

Após a execução, os arquivos abaixo serão criados ou sobrescritos no diretório atual:

- `clubs.csv`
- `players.csv`

## Entrada esperada

O arquivo de entrada deve estar no formato JSONL, com um objeto JSON por linha. Cada objeto representa um clube e pode conter uma lista de jogadores.

Exemplo simplificado:

```json
{"club_id":"SCCP","name":"Sport Club Corinthians Paulista","championship":"SERIE A","founding_date":"1910-09-01","city":"São Paulo","state":"SP","country":"Brasil","stadium":"Neo Química Arena","president":"Augusto Melo","nickname":"Timão","colors":["preto","branco"],"players":[{"player_id":"SCCP-10","name":"Rodrigo Garro","age":26,"goals":8,"debut_date":"2024-01-18","position":"Meia","shirt_number":10}]}
```

## Saídas geradas

### `clubs.csv`

Colunas geradas, nesta ordem:

| Coluna | Origem |
| --- | --- |
| Id do Clube | `club_id` |
| Nome | `name` |
| Campeonato | `championship` |
| Data de Fundação | `founding_date` |
| Cidade | `city` |
| Estado | `state` |
| País | `country` |
| Estádio | `stadium` |
| Presidente | `president` |
| Apelido | `nickname` |
| Cores | `colors` |

### `players.csv`

Colunas geradas, nesta ordem:

| Coluna | Origem |
| --- | --- |
| Id do Clube | `club_id` do clube |
| Id do Jogador | `players[].player_id` |
| Nome | `players[].name` |
| Idade | `players[].age` |
| Gols | `players[].goals` |
| Data de Estreia | `players[].debut_date` |
| Posição | `players[].position` |
| Número da Camisa | `players[].shirt_number` |

## Regras implementadas

- Apenas clubes dos campeonatos `SERIE A` e `SERIE B` são exportados.
- Clubes de outros campeonatos não aparecem em `clubs.csv` nem em `players.csv`.
- Um clube sem jogadores continua aparecendo em `clubs.csv`, desde que passe no filtro de campeonato.
- Um clube sem jogadores não gera linhas em `players.csv`.
- Cada jogador recebe o `club_id` do clube correspondente.
- Campos ausentes ou nulos são exportados como campo vazio.
- O campo `colors` é convertido para uma string separada por pipe, por exemplo: `preto|branco`.
- Datas inválidas em `founding_date` e `debut_date` são exportadas como campo vazio.
- Linhas JSON malformadas são ignoradas e o processamento continua.
- Os CSVs são gerados em UTF-8, com cabeçalho e separador por vírgula.
- Campos com vírgula, aspas ou quebra de linha são escapados pelo módulo `csv`, seguindo o comportamento esperado para CSV no padrão RFC 4180.

## Validações realizadas

Foram realizadas validações manuais com:

- arquivo de exemplo `sample_clubes (3).jsonl`;
- linha JSON malformada;
- data inválida;
- clube fora dos campeonatos aceitos;
- clube sem jogadores;
- campos nulos ou ausentes;
- campo contendo vírgula, para confirmar escape correto no CSV.

Comando usado para validar sintaxe:

```bash
python3 -m py_compile main.py
```

Comando usado para gerar os arquivos finais:

```bash
python3 main.py "sample_clubes (3).jsonl"
```

## Estrutura do projeto

```text
.
├── checklist_desenvolvimento.md
├── clubs.csv
├── enunciado_desafio.md
├── enunciado_desafio.pdf
├── main.py
├── players.csv
├── pyproject.toml
├── poetry.lock
└── sample_clubes (3).jsonl
```
