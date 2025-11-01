# 🎮 Mini Jogos em Python com Pygame

Este repositório contém dois jogos simples desenvolvidos em **Python 3.12** utilizando a biblioteca **Pygame**:

* 🏓 **Pong** — o clássico jogo de rebater a bola entre duas raquetes.
* 🎯 **Acerte o Alvo** — um jogo de reflexos e precisão com sistema de pontuação.

---

## 🧩 Estrutura do Projeto

```
📁 projeto-jogos-pygame/
├── pong.py
├── acerte-alvo.py
└── README.md
```

---

## 🚀 Requisitos

Antes de rodar os jogos, certifique-se de ter o **Python 3.12** e o **Pygame** instalados.

### Instalação do Pygame:

```bash
pip install pygame
```

---

## 🏓 Pong

Um jogo clássico onde dois jogadores controlam raquetes para rebater a bola e marcar pontos.

### 🎮 Controles:

* **Jogador 1:**

  * `W` → Mover para cima
  * `S` → Mover para baixo

* **Jogador 2:**

  * `↑` (seta para cima) → Mover para cima
  * `↓` (seta para baixo) → Mover para baixo

### 🧠 Objetivo:

Evite que a bola ultrapasse sua raquete. Cada vez que o oponente erra, você marca pontos.

### 🖼️ Prévia do jogo:

> *(Insira aqui uma imagem do Pong rodando)*
> ![Screenshot Pong](imagens/pong.png)

### ▶️ Como rodar:

```bash
python pong.py
```

---

## 🎯 Acerte o Alvo

Um jogo simples de clique onde o objetivo é **acertar o alvo vermelho** na tela.
A cada acerto você ganha pontos; a cada erro, perde pontos.

### 🧠 Objetivo:

Clique o mais rápido e precisamente possível no quadrado vermelho para acumular pontos.

### 🔊 Sons:

* `acerto.wav` → Tocado ao acertar o alvo
* `erro.wav` → Tocado ao errar o clique

Certifique-se de que os arquivos de som estejam na mesma pasta do código.

### 🖼️ Prévia do jogo:

> *(Insira aqui uma imagem do Acerte o Alvo rodando)*
> ![Screenshot Acerte o Alvo](imagens/acerte-alvo.png)

### ▶️ Como rodar:

```bash
python acerte-alvo.py
```

---

## 💡 Tecnologias Utilizadas

* **Python 3.12**
* **Pygame**

---

## 👨‍💻 Autor

Desenvolvido por **Jerfeson Silva Santos** — projeto didático em Python para praticar lógica de programação, eventos e colisões com Pygame.