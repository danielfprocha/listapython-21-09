# Lista de Exercícios em Python (21/09)

Lista de exercícios de **Python** que parte de condicionais simples e chega à **Programação Orientada a Objetos**, com um tema em comum: dispositivos e sensores de uma casa/rede inteligente (controle de acesso, leitura de temperatura, luminárias e dispositivos IoT).

## Exercícios

### Exercício 1: Controle de acesso (`ex001.py`)

Lê o nível de acesso do usuário e, se for maior ou igual a 5, destrava a porta e exibe "Acesso Liberado". Caso contrário, exibe "Acesso Negado: permissão insuficiente".

**Conceitos:** variáveis inteiras e booleanas, `input`, estrutura condicional `if`/`else`.

### Exercício 2: Análise de temperaturas (`ex002/`)

A função `calcular_temperatura` (em `calculo.py`) recebe uma lista de leituras e retorna a **temperatura média** do dia e **quantas vezes ultrapassou 30 °C** (alerta de calor). O `main.py` chama a função e imprime os resultados.

**Conceitos:** funções com retorno de múltiplos valores, laço `for`, módulos e `import`, f-strings.

### Exercício 3: Luminária inteligente (`ex003/`)

A classe `LuminariaSmart` representa uma luminária com `id`, estado (ligada ou desligada) e intensidade. Ela tem o método `inverter()`, que alterna o estado, e `ajustar_intensidade()`, que só aceita valores de 0 a 100.

**Conceitos:** classes, atributos, métodos, validação de valores, instanciação de objetos.

### Exercício 4: Hub central de dispositivos IoT (`ex004/`)

- `DispositivoIoT`: guarda o nome e o nível de bateria do dispositivo, que deve ficar entre 0 e 100.
- `HubCentral`: mantém a lista de dispositivos conectados, permite adicionar novos e gera um relatório com o nome dos que estão com bateria abaixo de 20%.

**Conceitos:** composição entre classes, listas de objetos, iteração e construção de strings, módulos separados por classe.

## Conceitos praticados

- Variáveis, tipos básicos e entrada de dados com `input`
- Condicionais (`if`/`else`) e laços (`for`)
- Funções com parâmetros e múltiplos retornos
- Organização do código em módulos
- Classes, atributos e métodos
- Validação de dados na criação e na alteração de objetos
- Relação entre objetos (um hub que gerencia vários dispositivos)

