# Converter PDF para Markdown

> Converta o PDF em Markdown para facilitar a leitura
>
> User context
>
> Attachments:
> - enunciado_desafio.pdf: `./enunciado_desafio.pdf`

<details><summary>5 previous messages</summary>

> Vou extrair o texto do PDF primeiro e dar uma olhada na estrutura para transformar em Markdown legível, preservando títulos, listas e blocos de código quando aparecerem.
>
> O PDF tem 4 páginas e parece ter sido gerado pelo Chromium, então a extração de texto deve ser bem limpa. Agora vou converter para texto bruto e revisar o resultado antes de montar o `.md`.
>
> A extração veio sem sinais de OCR quebrado; só há que reorganizar quebras de página e tabelas. Vou criar `enunciado_desafio.md` com uma versão limpa e fácil de ler.
>
> <details><summary>Created a file</summary>
>
> - Wrote `./enunciado_desafio.md` (+121 -0)
>
> </details>
>
> O Markdown já foi criado. Vou fazer uma passada rápida no arquivo final para conferir se os títulos, tabelas e exemplo JSON ficaram renderizáveis.
</details>

Convertido. Criei o Markdown em:

[enunciado_desafio.md](./enunciado_desafio.md)

Também conferi o arquivo final: ele tem 121 linhas, com títulos, tabelas, listas e o exemplo JSON formatados para leitura/renderização em Markdown.

> A partir das instruções do arquivo Markdown, construa uma lista de tarefas, como um checkpoint, do que precisa ser construido para este produto
>
> User context
>
> Attachments:
> - enunciado_desafio.md: `./enunciado_desafio.md`

<details><summary>1 previous message</summary>

> Vou usar o Markdown como fonte e organizar isso como um checklist de implementação, cobrindo entrada, transformação, saída, robustez e entrega.
</details>

**Checklist Do Produto**

- [ ] Definir a linguagem e estrutura inicial do projeto.
- [ ] Criar um programa executável que receba o caminho do arquivo JSONL por parâmetro.
- [ ] Ler o arquivo JSONL linha a linha, sem carregar tudo em memória.
- [ ] Fazer o parse de cada linha como JSON.
- [ ] Ignorar registros JSON malformados sem interromper o processamento.
- [ ] Filtrar apenas clubes da `SERIE A` e `SERIE B`.
- [ ] Gerar o arquivo `clubs.csv` com cabeçalho em UTF-8.
- [ ] Mapear os campos do clube para as colunas exigidas em português.
- [ ] Transformar `colors` em texto separado por pipe, exemplo: `preto|branco`.
- [ ] Tratar `colors` ausente, nulo ou vazio como campo vazio.
- [ ] Validar `founding_date` e manter apenas datas válidas no formato `yyyy-MM-dd`.
- [ ] Substituir campos ausentes ou nulos por vazio no CSV.
- [ ] Gerar o arquivo `players.csv` com cabeçalho em UTF-8.
- [ ] Para cada jogador, incluir o `club_id` do clube correspondente.
- [ ] Mapear os campos dos jogadores para as colunas exigidas em português.
- [ ] Validar `debut_date` e manter apenas datas válidas no formato `yyyy-MM-dd`.
- [ ] Garantir que clubes sem jogadores apareçam em `clubs.csv`, mas não gerem linhas em `players.csv`.
- [ ] Usar escrita CSV compatível com RFC 4180, escapando vírgulas, aspas e quebras de linha.
- [ ] Gerar `clubs.csv` e `players.csv` a partir do arquivo `sample_clubes.jsonl`.
- [ ] Criar um `README.md` explicando como rodar o programa.
- [ ] Documentar no README o parâmetro de entrada com o caminho do JSONL.
- [ ] Incluir exemplos de comando para execução.
- [ ] Adicionar validações ou testes para datas inválidas, campos nulos, campos ausentes, clubes fora do filtro e jogadores ausentes.
- [ ] Conferir se os cabeçalhos dos CSVs estão exatamente como o enunciado pede.
- [ ] Conferir se a ordem das colunas está exatamente como o enunciado pede.
- [ ] Revisar o código para clareza, organização, robustez e eficiência com arquivos grandes.
- [ ] Preparar o repositório público no GitHub com código, CSVs gerados e README.

> Crie um Markdown com essa lista para me guiar durante o desenvolvimento

<details><summary>2 previous messages</summary>

> Vou salvar esse checklist como um arquivo Markdown no projeto, deixando pronto para você marcar os itens conforme for implementando.
>
> <details><summary>Created a file</summary>
>
> - Wrote `./checklist_desenvolvimento.md` (+78 -0)
>
> </details>
</details>

Criei o checklist em Markdown aqui:

[checklist_desenvolvimento.md](./checklist_desenvolvimento.md)

Organizei por etapas: estrutura inicial, leitura da entrada, regras de negócio, geração dos CSVs, formatação, robustez, validação e entrega.

> A regra de negócio já está feita, agora preciso atualizar o checklist com o que foi implementado
>
> User context
>
> Attachments:
> - main.py: `./main.py`

<details><summary>6 previous messages</summary>

> Vou conferir o `main.py` e o checklist atual para marcar apenas o que de fato já está implementado.
>
> <details><summary>Explored 2 files, a list</summary>
>
> - Read `./main.py`
> - Read `./checklist_desenvolvimento.md`
> - Listed files
>
> </details>
>
> Pelo `main.py`, a regra de filtro por campeonato e a relação clube-jogadores já estão implementadas. Vou atualizar o checklist com cuidado: marco o que existe hoje e deixo em aberto pontos que ainda precisam ajuste, como cabeçalhos em português, parâmetro de entrada e escaping RFC 4180.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./checklist_desenvolvimento.md` (+25 -25)
>
> </details>
>
> Checklist atualizado. Vou só reler a parte modificada para garantir que nada ficou marcado de forma otimista demais.
>
> <details><summary>Explored a file</summary>
>
> - Read `./checklist_desenvolvimento.md`
>
> </details>
</details>

Atualizei o checklist em:

[checklist_desenvolvimento.md](./checklist_desenvolvimento.md)

Marquei como concluídas as partes já implementadas no `main.py`, principalmente leitura linha a linha, filtro `SERIE A`/`SERIE B`, geração dos CSVs, tratamento de nulos/ausentes, `colors` com pipe e escrita incremental.

Deixei em aberto o que ainda precisa ajuste, como entrada por parâmetro, cabeçalhos em português, validação real de datas, robustez contra JSON malformado e escaping CSV RFC 4180.

> Refatore o código e possibilite a inserção do caminho do arquivo por parâmetro.
> Também, faça a validação das ajustes realizados e atualize o checklist
>
> User context
>
> Attachments:
> - main.py: `./main.py`

<details><summary>20 previous messages</summary>

> Vou refatorar o `main.py` para aceitar o caminho via argumento de linha de comando, aproveitar o módulo `csv` para escapar corretamente e endurecer a leitura contra linhas inválidas. Depois rodo o programa com o sample e atualizo o checklist com o que ficou validado.
>
> <details><summary>Explored 4 files</summary>
>
> - Read `./main.py`
> - Read `./pyproject.toml`
> - Read `./checklist_desenvolvimento.md`
> - Read `./sample_clubes (3).jsonl`
>
> </details>
>
> O código já avançou bastante em relação ao checklist: cabeçalhos em português, `csv.writer` e validação real de datas já aparecem. Vou fazer a refatoração final em cima disso, deixando o processamento mais explícito e aceitando `python main.py caminho/do/arquivo.jsonl`.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./main.py` (+111 -59)
>
> </details>
>
> A refatoração entrou. Agora vou validar em três frentes: sintaxe, execução com o sample usando argumento, e uma leitura rápida dos CSVs gerados para confirmar cabeçalhos e escaping.
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `python main.py 'sample_clubes (3).jsonl'`
> - Ran `python -m py_compile main.py`
>
> </details>
>
> O ambiente não tem o comando `python`, então vou validar com `python3`, que é o binário disponível mais comum nesse setup.
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `python3 main.py 'sample_clubes (3).jsonl'`
> - Ran `python3 -m py_compile main.py`
>
> </details>
>
> A execução e a compilação passaram sem erro. Vou conferir os arquivos gerados e alguns casos importantes, como cabeçalho em português e campo com vírgula escapado.
>
> <details><summary>Explored 2 files, ran a command</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./clubs.csv`
> - Read `./players.csv`
>
> </details>
>
> - Ran `wc -l clubs.csv players.csv`
>
> </details>
>
> A saída do sample está coerente: 5 clubes mais cabeçalho, 8 jogadores mais cabeçalho, e o presidente com vírgula foi escapado corretamente. Vou fazer mais uma validação pequena com dados problemáticos em `/tmp` e depois regenero os CSVs finais com o sample.
>
> <details><summary>Ran a command</summary>
>
> - Ran `printf '%s
> ' '{"club_id":"BADDATE","name":null,"championship":"SERIE A","founding_date":"2024-02-31","colors":["azul","branco"],"players":[{"player_id":"P1","debut_date":"2024-13-01"}]}' 'not-json' '{"club_id":"OUT","championship":"SEM CAMPEONATO","players":[{"player_id":"OUT-1"}]}' '{"club_id":"NOPLAYERS","championship":"SERIE B","players":null}' > /tmp/bdc_validation.jsonl`
>
> </details>
>
> O arquivo de validação temporário já está montado com data inválida, JSON malformado, clube fora do filtro e jogadores ausentes. Vou executar contra ele e verificar se o processamento continua sem cair.
>
> <details><summary>Explored 2 files, ran 2 commands</summary>
>
> - Ran `python3 main.py`
>
> - Ran `python3 main.py /tmp/bdc_validation.jsonl`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./clubs.csv`
> - Read `./players.csv`
>
> </details>
>
> </details>
>
> A validação com dados problemáticos também passou: a linha malformada foi ignorada, datas inválidas viraram campo vazio, clube fora do filtro ficou fora e clube sem jogadores continuou no `clubs.csv`. Vou regenerar os CSVs finais com o sample e então marcar o checklist.
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 main.py 'sample_clubes (3).jsonl'`
>
> </details>
>
> Os CSVs finais voltaram a ser gerados pelo sample. Agora vou atualizar o checklist com o que foi implementado e validado nesta rodada.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./checklist_desenvolvimento.md` (+16 -16)
>
> </details>
>
> Checklist atualizado. Vou fazer uma última leitura dos arquivos alterados e do estado do projeto para te devolver um resumo preciso.
>
> <details><summary>Explored 2 files, ran a command</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./checklist_desenvolvimento.md`
> - Read `./main.py`
>
> </details>
>
> - Ran `git diff -- main.py checklist_desenvolvimento.md clubs.csv players.csv`
>
> </details>
</details>

Refatorei o código em [main.py](./main.py:1) e atualizei o checklist em [checklist_desenvolvimento.md](./checklist_desenvolvimento.md:1).

O que mudou:
- `main.py` agora recebe o caminho do JSONL por parâmetro:
  ```bash
  python3 main.py "sample_clubes (3).jsonl"
  ```
- Removi o caminho fixo `PATH_TO_SAMPLE`.
- Separei melhor as responsabilidades: parse de argumentos, leitura JSONL, sanitização de clube, sanitização de jogador e geração dos CSVs.
- Mantive leitura linha a linha, sem carregar o arquivo inteiro em memória.
- Reforcei robustez para JSON malformado, dados que não sejam objeto, `players` inválido e jogadores inválidos.
- Mantive cabeçalhos em português e escrita com `csv.writer`, com escaping correto.
- Validação real de datas continua usando `datetime.strptime`.

Validações feitas:
- `python3 -m py_compile main.py` passou.
- `python3 main.py "sample_clubes (3).jsonl"` passou e regenerou `clubs.csv` e `players.csv`.
- Testei arquivo temporário com JSON inválido, datas inválidas, clube fora do filtro e clube sem jogadores.
- Confirmei amostra dos CSVs gerados, incluindo escape do campo `"Pedro Lourenço, Filho"`.

Observação: o comando `python` não existe nesse ambiente, então usei `python3`. README ainda está pendente no checklist.

> Perfeito, com isso, só está criarmos o README.md com as instruções e informações necessárias. Inicie a sua criação de acordo com o que é pedido neste arquivo Markdown, se não tiver informações o suficiente sobre algo, deixe sinalizado no arquivo a ser criado que irei revisar e completá-lo.
>
> User context
>
> Attachments:
> - enunciado_desafio.md: `./enunciado_desafio.md`

<details><summary>8 previous messages</summary>

> Vou montar o `README.md` a partir do enunciado e do estado atual do projeto, com instruções claras de execução, arquivos gerados e observações de robustez. Onde houver algo que dependa da sua decisão final, deixo marcado para revisão.
>
> <details><summary>Explored 2 files, a list</summary>
>
> - Read `./enunciado_desafio.md`
> - Listed files
> - Read `./main.py`
>
> </details>
>
> Tenho as informações necessárias para um README útil. Vou criar o arquivo e deixar sinalizações explícitas para você revisar apenas em pontos externos ao código, como link do repositório e conversa de IA.
>
> <details><summary>Created a file</summary>
>
> - Wrote `./README.md` (+144 -0)
>
> </details>
>
> O README foi criado. Vou conferir a renderização textual e, como isso fecha parte do checklist, atualizar os itens correspondentes.
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./README.md`
> - Read `./checklist_desenvolvimento.md`
>
> </details>
>
> O README cobre execução, parâmetro de entrada e exemplos. Vou marcar esses pontos no checklist, mantendo pendente só o que depende da publicação no GitHub.
>
> <details><summary>Edited a file</summary>
>
> - Wrote `./checklist_desenvolvimento.md` (+4 -4)
>
> </details>
</details>

Criei o [README.md](./README.md:1) com:

- descrição do desafio;
- requisitos;
- comando de execução com o caminho do JSONL por parâmetro;
- descrição dos arquivos `clubs.csv` e `players.csv`;
- regras implementadas;
- validações realizadas;
- estrutura do projeto;
- itens `TODO` para você revisar/completar.

Também atualizei o [checklist_desenvolvimento.md](./checklist_desenvolvimento.md:1), marcando como concluídos os itens relacionados ao README. Ficaram pendentes apenas as etapas externas de publicação no GitHub e compartilhamento do link.
