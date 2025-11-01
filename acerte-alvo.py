# Baixar o Pygame e Importar o Pygame

import pygame
import random

# Inicia o Pygame
pygame.init()
pygame.mixer.init()

# Variaveis Elevantes para o Jogo
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption('Acerte o Alvo!')

# Cores
PRETO = (0, 0, 100)
BRANCO = (255, 255, 255)
VERMELHO = (0, 225, 0)

relogio = pygame.time.Clock()
rodando = True

# Largura e altura do alvo
TAMANHO_ALVO = 25

# Onde ele vai estar, x, y
alvo_rect = pygame.Rect(375, 275, TAMANHO_ALVO, TAMANHO_ALVO)

pontos = 0
fonte = pygame.font.SysFont("bahnschrift", 35)

som_acerto = pygame.mixer.Sound("acerto.wav")
som_erro = pygame.mixer.Sound("erro.wav")

while rodando:
    # 1. Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

              # --- NOVO ---
        # Verifica se o evento foi um clique do mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            # 'event.pos' é a coordenada (x, y) do clique
            # 'collidepoint' checa se o ponto (o clique) está dentro do rect
            if alvo_rect.collidepoint(event.pos):
                print("ACERTOU!")                    
            if alvo_rect.collidepoint(event.pos):
                # --- NOVO ---
                # Calcula uma nova posição X aleatória
                alvo_rect.x = random.randrange(0, LARGURA_TELA - TAMANHO_ALVO)
                # Calcula uma nova posição Y aleatória
                alvo_rect.y = random.randrange(0, ALTURA_TELA - TAMANHO_ALVO)       
                pontos += 1
                som_acerto.play()
            else:
                pontos -= 2
                som_erro.play()
                if pontos < 0: pontos = 0
               
    # 3. Desenho
    tela.fill(PRETO)

    pygame.draw.rect(tela, VERMELHO, alvo_rect)

    # --- NOVO ---
    # Renderiza o texto (transforma em imagem)
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO)
    # Desenha o texto na tela
    tela.blit(texto_pontos, (10, 10))

    # 4. Atualização
    pygame.display.flip()
    relogio.tick(60)

pygame.quit()