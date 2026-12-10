<div align="center">

# 🎓 Na Hora da Prova

![Estilo](https://img.shields.io/badge/Estilo-Pixel_Art-blueviolet?style=for-the-badge)
![Gênero](https://img.shields.io/badge/G%C3%AAnero-Plataforma_2D-orange?style=for-the-badge)
![Engine](https://img.shields.io/badge/Made%20with-Pygame-blue?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Jog%C3%A1vel-success?style=for-the-badge)

**Atravesse o campus, pegue seu crachá e chegue a tempo na prova!**

<img src="img/tela_inicial.jpg" width="640" alt="Tela inicial de Na Hora da Prova"/>

*Projeto final da disciplina Introdução à Programação — CIn/UFPE · Equipe 6*

</div>

---

## 📑 Sumário

- [Sobre o jogo](#-sobre-o-jogo)
- [Itens coletáveis](#️-itens-coletáveis)
- [Membros da equipe](#-membros-da-equipe)
- [Sinopse e objetivo](#-sinopse-e-objetivo)
- [Funcionalidades](#-funcionalidades)
- [Capturas de tela](#-capturas-de-tela)
- [Arquitetura do projeto](#-arquitetura-do-projeto)
- [Ferramentas e bibliotecas](#️-ferramentas-bibliotecas-e-frameworks)
- [Conceitos da disciplina](#-conceitos-da-disciplina-utilizados)
- [Divisão de trabalho](#-divisão-de-trabalho)
- [Desafios e lições aprendidas](#-desafios-erros-e-lições-aprendidas)
- [Como jogar](#-como-jogar)

---

## 🎮 Sobre o jogo

**Na Hora da Prova** é um jogo de plataforma 2D em pixel art ambientado no campus da UFPE. Você é um estudante atrasado para a prova e precisa atravessar o campus correndo, do Churrasquito até o Centro de Informática (CIn), antes que o cronômetro zere e você seja reprovado.

Pelo caminho, é preciso recolher os **3 crachás** e **pelo menos 20 canetas** (sem eles não dá para fazer a prova!), aproveitar itens que ajudam, como café e energético, e tomar cuidado com o que atrapalha: a caipirinha, embaralha seus controles, e o hambúrguer ,deixa você pesado demais para continuar.

> [!WARNING]
> Se o tempo acabar ou você pegar 3 hambúrgueres, é reprovação certa.

---

## 🛍️ Itens Coletáveis

Ao percorrer o campus, você encontrará itens espalhados pelo mapa. Basta passar por cima deles para coletá-los:

| Item | Nome | Tipo | Efeito |
| :---: | :--- | :---: | :--- |
| <img src="img/coletavel_cracha.png" width="40"/> | **Crachá** | 🎯 Essencial | Colete os **3 crachás** do mapa para poder fazer a prova. |
| <img src="img/coletavel_caneta.png" width="40"/> | **Caneta** | 🎯 Essencial | Colete **no mínimo 20 canetas** para poder fazer a prova. |
| <img src="img/coletavel_cafe.png" width="40"/> | **Café** | ✅ Bônus | Adiciona **+5 segundos** ao cronômetro. |
| <img src="img/coletavel_energetico.png" width="40"/> | **Energético** | ✅ Bônus | Aumenta sua velocidade (de 5 para 8) por **6 segundos**. |
| <img src="img/coletavel_caipi.png" width="40"/> | **Caipirinha** | ⚠️ Armadilha | **Inverte os controles** do teclado por **6 segundos**. |
| <img src="img/coletavel_hamburguer.png" width="40"/> | **Hambúrguer** | ⚠️ Armadilha | Ao pegar **3 hambúrgueres**, você fica cheio demais e é reprovado. |

---

## 👥 Membros da Equipe

| Membro |
|---|
| *Isabel Aguiar Maia* |
| *Juliana Alves Correia Neves* |
| *Kal el Braga Distassi* |
| *Manuela Cavalcante Marrone* |
| *Maria Victória de Vera Cruz Evangelista Silva* |
| *Miguel Arthur de França Beltrão* |

---

## 📖 Sinopse e Objetivo

O dia da prova chegou e, como sempre, você saiu atrasado. Entre você e a sala de aula estão vários prédios do campus: CFCH, CAC, CTG, Área 2, Observatório, CCEN e, finalmente, o CIn. O único jeito de chegar a tempo é correr, pular obstáculos e escolher bem o que pegar pelo caminho.

| Resultado | Condição |
|:---:|:---|
| 🏆 **Vitória** | Coletar os 3 crachás e pelo menos 20 canetas antes de o tempo acabar. |
| 💀 **Derrota** | O cronômetro zerar (você começa com **90 segundos**) ou pegar 3 hambúrgueres. |

### 🧑‍🎓 Personagens Jogáveis

- **Estudante1** (menina) e **Estudante2** (menino): na tela de seleção, escolha com qual deles você vai enfrentar a corrida até a prova. Os dois têm animações próprias de parado, correndo e caindo.

### 🗺️ Cenário

O mapa é um único cenário panorâmico de rolagem lateral (6720 × 720 px) que percorre o campus, com câmera que acompanha o jogador. O nível é montado a partir de uma matriz de 18 linhas × 168 colunas.

<details>
<summary><b>Ver quantidade de elementos no mapa</b></summary>

<br>

| Elemento | Quantidade |
|---|:---:|
| Crachás | 3 |
| Canetas | 25 |
| Cafés | 10 |
| Energéticos | 8 |
| Caipirinhas | 9 |
| Hambúrgueres | 9 |

</details>

---

## 🚀 Funcionalidades

- **Plataforma 2D com física**: gravidade, pulo e colisão horizontal e vertical com os blocos do cenário.
- **Câmera com rolagem lateral**: acompanha o jogador pelo mapa panorâmico, sem ultrapassar as bordas.
- **Animações do personagem**: sprites de parado, correndo (3 frames) e caindo, com espelhamento conforme a direção.
- **Itens com efeitos temporais**: energético (velocidade), caipirinha (controles invertidos) e café (tempo extra).
- **Cronômetro regressivo**: 91 segundos para concluir o desafio.
- **HUD em tempo real**: contadores de crachás, canetas e hambúrgueres, além dos efeitos ativos com contagem regressiva.
- **Telas do jogo**: inicial, instruções, seleção de personagem, vitória e derrota.
- **Trilha sonora e efeitos**: músicas para o menu e para a partida, além de sons de pulo, coleta de item, vitória e game over.
- **Editor de fases próprio** (`editor.py`): desenhe o mapa com o mouse e exporte a matriz para o jogo.
- **Reinício rápido**: tecla `P` a qualquer momento, ou `Enter` nas telas de vitória e derrota.

---

## 📸 Capturas de Tela

<div align="center">

<img src="img/tela_instrucoes.png" width="600" alt="Tela de instruções"/>

*📋 Instruções: objetivo e efeito de cada item do jogo*

<img src="img/tela_selecao.jpeg" width="600" alt="Seleção de personagem"/>

*🧑‍🎓 Seleção de personagem: escolha entre Elane e João Lucas*

<img src="img/pano_final.png" width="100%" alt="Mapa completo do campus"/>

*🗺️ Mapa completo: do Churrasquito ao CIn, passando por CFCH, CAC, CTG, Observatório e CCEN*

</div>

<!-- Sugestão: adicionar aqui prints da partida em andamento (HUD, itens e plataformas) -->

---

## 🧱 Arquitetura do Projeto

O jogo foi desenvolvido com a biblioteca Pygame e estruturado de forma modular. A pasta `img/` guarda os recursos visuais, a pasta `som/` guarda os áudios, e os arquivos de código ficam na raiz:

```
projeto_final6/
│
├── img/
│   ├── estudante1_*.png    — sprites do Estudante 1 (parado, correndo1-3, caindo)
│   ├── estudante2_*.png    — sprites do Estudante 2 (parado, correndo1-3, caindo)
│   ├── coletavel_*.png     — ícones dos itens
│   ├── pano_final.png      — mapa panorâmico usado como fundo da partida
│   ├── tijolo.jpeg         — textura dos blocos sólidos
│   └── tela_*.jpg/png      — telas de início, instruções, seleção, vitória e derrota
│
├── som/
│   ├── musicatelainicio.mp3 — música dos menus
│   ├── backgroundmusic.mp3  — música da partida
│   ├── jump.mp3 / item.mp3 / select.mp3 — efeitos sonoros
│   └── victory.mp3 / gameover.mp3       — sons de fim de jogo
│
├── main.py         — loop principal, estados de tela, matriz do mundo, HUD e regras de vitória/derrota
├── personagem.py   — classe Personagem: movimento, física, animação e efeitos dos itens
├── mundo.py        — classe Mundo: constrói blocos e coletáveis a partir da matriz
├── selecao.py      — classe TelaSelecao: tela e cursor de escolha do personagem
└── editor.py       — editor visual de mapas (ferramenta de desenvolvimento)
```

**Descrição dos módulos principais:**

- **`main.py`**: arquivo principal. Inicializa o Pygame, carrega telas e sons e define a matriz `dados_mundo`. Contém o loop `while correr`, que alterna entre os estados `inicial`, `instrucoes`, `selecao`, `jogando`, `vitoria` e `derrota`. Também detecta a coleta de itens, atualiza o cronômetro, desenha o HUD e decide o resultado da partida.
- **`personagem.py`**: define a classe `Personagem`. Cuida da leitura do teclado, gravidade, pulo, colisões, animação por frames e dos efeitos temporários de energético e caipirinha.
- **`mundo.py`**: define a classe `Mundo`. Percorre a matriz e cria as listas de blocos sólidos e de cada tipo de coletável, aplicando contorno branco nos itens para destacá-los no cenário. Também desenha tudo na tela deslocado pela câmera.
- **`selecao.py`**: define a classe `TelaSelecao`, que mostra o cursor sobre o personagem escolhido e devolve a seleção quando o jogador confirma.
- **`editor.py`**: ferramenta para montar o nível. Cada clique em uma célula alterna o tipo de elemento (0 a 7), e a matriz é impressa no terminal para ser colada na `main.py`.

### 🧩 Legenda da matriz do mundo

| Valor | Elemento |
|:---:|:---|
| `0` | Vazio |
| `1` | Tijolo (bloco sólido) |
| `2` | Crachá |
| `3` | Caneta |
| `4` | Energético |
| `5` | Caipirinha |
| `6` | Hambúrguer |
| `7` | Café |

---

## 🛠️ Ferramentas, Bibliotecas e Frameworks

| Ferramenta | Justificativa |
|---|---|
| **Python** | Linguagem principal do projeto, indicada pela disciplina |
| **Pygame** | Biblioteca para jogos 2D: renderização gráfica, captura de eventos, áudio e colisões |
| **Git/GitHub** | Controle de versão e colaboração entre os integrantes |
| **VS Code** | Ambiente de desenvolvimento utilizado pela equipe *(ajustar se necessário)* |
| **Editor de mapas próprio** | Criação visual do nível, sem precisar escrever a matriz à mão |

---

## 📚 Conceitos da Disciplina Utilizados

- **Programação Orientada a Objetos (POO)**: o jogo é organizado em classes, cada uma responsável por uma parte bem definida: `Personagem` (`personagem.py`), `Mundo` (`mundo.py`) e `TelaSelecao` (`selecao.py`).

- **Encapsulamento**: a classe `Personagem` cuida sozinha da sua física e dos seus efeitos. Métodos como `handle_movement()`, `atualizar_animacao()`, `ativar_energetico()` e `inverter_controles()` escondem os detalhes de gravidade, colisão, troca de frames e duração dos efeitos, e o `main.py` só precisa chamá-los.

- **Listas**: em `mundo.py`, `bloco_list`, `cracha_list`, `caneta_list`, `energetico_list`, `caipi_list`, `hamburguer_list` e `cafe_list` guardam todos os elementos do mapa. Em `personagem.py`, `sprite_correndo` guarda os frames da animação de corrida. A coleta em `main.py` itera sobre uma cópia da lista (`lista[:]`) para remover o item coletado com segurança.

- **Matrizes (listas de listas)**: o nível inteiro é descrito por `dados_mundo`, uma matriz de 18 × 168 em que cada número representa um tipo de elemento. O `Mundo` converte essa matriz em blocos e itens na tela.

- **Tuplas**: cada elemento do mundo é guardado como uma tupla `(imagem, retângulo)`, e as cores e posições também são tuplas.

- **Condicionais**: em `main.py`, blocos `if/elif` controlam o estado atual da tela e as regras de fim de jogo. Em `personagem.py`, condicionais definem se os controles estão invertidos, se a velocidade está aumentada e qual sprite exibir.

- **Laços de repetição**: o loop principal `while correr` mantém o jogo rodando a 60 FPS. Laços `for` percorrem a matriz do mundo, as listas de blocos para detectar colisões, as listas de itens para detectar coleta e os eventos do teclado.

- **Funções**: o código é separado em funções com responsabilidades claras, como `reiniciar_jogo()`, `desenhar_grade()` e `adicionar_contorno()`.

- **Máquina de estados**: a variável `estado_tela` controla em que parte do jogo o jogador está, e cada estado define o que é desenhado e quais teclas respondem.

- **Modularização**: o projeto é dividido em arquivos com funções distintas, importados no `main.py` (`from personagem import Personagem`, `from mundo import Mundo`, `from selecao import TelaSelecao`).

---

## 📝 Divisão de Trabalho

- **Isabel Aguiar Maia**: *Responsável pela estruturação da base geral do jogo, desenvolveu as plataformas, o HUD, a branch do editor de fases e a documentação técnica (README).*
- **Juliana Alves Correia Neves**: *Desenvolveu a estruturação e a disposição geral do mapa, criou o plano de fundo contínuo e integrou as músicas e efeitos sonoros.*
- **Kal el Braga Distassi**: *Desenvolveu a mecânica de colisão, criou a arte dos itens coletáveis, desenvolveu as telas inicial, de vitória e de derrota e ajudou na implementação de itens coletáveis (hambúrguer).*
- **Manuela Cavalcante Marrone**: *Responsável pelo sistema de itens coletáveis (convertendo os sprites e implementando o crachá, a caneta e o café) e criou e implementou a tela de instruções do jogo.*
- **Maria Victória de Vera Cruz Evangelista Silva**: *Responsável pelo desenvolvimento da movimentação e das mecânicas principais, implementou o painel de seleção e atuou na criação e design dos personagens e dos elementos visuais do plano de fundo.*
- **Miguel Arthur de França Beltrão**: *Desenvolveu a movimentação contínua do mapa (scrolling), o sistema de câmera para acompanhar o personagem, o cronômetro e auxiliou na implementação de itens coletáveis (energético e caipirinha).*

---

## 📈 Desafios, Erros e Lições Aprendidas

**Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?**

Um erro que complicpou a elaboração do projeto foi construir o mapa à mão, editando números diretamente na matriz, o que tornava o nível difícil de ajustar e cheio de erros de posicionamento. Resolvemos criando o `editor.py`, um editor visual em que o mapa é montado com cliques do mouse e a matriz é exportada pronta para colar no jogo.

**Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**

Aprender a usar o Pygame e o GitHub, já que nenhum dos dois era do conhecimento prévio do grupo. Dentro do Pygame, os maiores obstáculos foram implementar a física de plataforma (gravidade, pulo e colisões separadas nos eixos horizontal e vertical) e a animação do personagem. Para evitar "tremidas" nos sprites, calculamos uma caixa de recorte comum a todos os frames (`get_bounding_rect` + `unionall`), de modo que o personagem não pule de posição ao trocar de animação.

**Quais as lições aprendidas durante o projeto?**

A principal lição foi a importância de separar responsabilidades desde o início, o que facilitou o trabalho em grupo. Também aprendemos que ferramentas de apoio, como o editor de mapas, economizam muito tempo, e que comunicação constante entre os membros é tão importante quanto o código em si.

---

## 🚀 Como Jogar

**Requisitos:**
- Python 3.x instalado
- Pygame 2.x instalado

**Instalação:**
```bash
# Clone o repositório
git clone <URL-DO-REPOSITORIO>

# Acesse a pasta do projeto
cd projeto_final6

# Instale o Pygame
pip install pygame

# Inicie o jogo
python main.py
```

**Controles:**

| Tecla | Ação |
|:---:|:---|
| **◀ ▶** ou **A D** | Andar para a esquerda e para a direita |
| **▲** ou **W** | Pular |
| **Enter** | Confirmar / avançar telas / reiniciar após vitória ou derrota |
| **◀ ▶** (na seleção) | Escolher o personagem |
| **P** | Reiniciar o jogo |

> [!IMPORTANT]
> Com a **caipirinha** ativa, os controles ficam invertidos: esquerda vira direita, direita vira esquerda e o pulo passa a ser **▼** ou **S**.

<details>
<summary><b>🛠️ Editor de mapas (opcional)</b></summary>

<br>

```bash
python editor.py
```

Digite `n` para começar um mapa em branco ou cole uma matriz existente. Use as setas para mover a câmera, clique em uma célula para alternar o tipo de elemento e aperte `S` (ou feche a janela) para imprimir a matriz no terminal.

</details>

---

<div align="center">

**Boa corrida e chegue a tempo na sua prova! 🏆**

</div>
