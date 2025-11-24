import pygame
import random

# --- CONFIGURAÇÕES INICIAIS ---
pygame.init()
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Defensores da Galáxia - PROJETO FINAL")
relogio = pygame.time.Clock()

# --- CORES E FONTES ---
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE_NEON = (57, 255, 20)
VERMELHO = (255, 50, 50)
AMARELO = (255, 255, 0)
AZUL = (50, 50, 255)

fonte_titulo = pygame.font.SysFont("Arial", 60, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 30)

# --- CLASSES (A FÁBRICA DE OBJETOS) ---

class Jogador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Desenhando a Nave com código (para não precisar de imagem externa)
        self.image = pygame.Surface((50, 40))
        self.image.set_colorkey(PRETO) # Faz o preto ficar transparente
        pygame.draw.polygon(self.image, VERDE_NEON, [(25, 0), (50, 40), (25, 30), (0, 40)])
        self.rect = self.image.get_rect()
        self.rect.centerx = LARGURA // 2
        self.rect.bottom = ALTURA - 10
        self.velocidade = 8
        self.vida = 100

    def update(self):
        # Movimento
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidade
        if teclas[pygame.K_RIGHT] and self.rect.right < LARGURA:
            self.rect.x += self.velocidade

    def atirar(self):
        tiro = Tiro(self.rect.centerx, self.rect.top)
        todos_sprites.add(tiro)
        grupo_tiros.add(tiro)

class Inimigo(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Desenhando o Monstro
        self.image = pygame.Surface((40, 40))
        self.image.set_colorkey(PRETO)
        pygame.draw.circle(self.image, VERMELHO, (20, 20), 20)
        pygame.draw.circle(self.image, BRANCO, (12, 15), 5) # Olho esquerdo
        pygame.draw.circle(self.image, BRANCO, (28, 15), 5) # Olho direito
        pygame.draw.arc(self.image, PRETO, (10, 20, 20, 10), 3.14, 6.28, 2) # Boca triste
        
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(LARGURA - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.velocidade_y = random.randrange(2, 6)
        self.velocidade_x = random.randrange(-2, 2)

    def update(self):
        self.rect.y += self.velocidade_y
        self.rect.x += self.velocidade_x
        
        # Se sair da tela, volta pro topo (Respawn)
        if self.rect.top > ALTURA or self.rect.left < -40 or self.rect.right > LARGURA + 40:
            self.rect.x = random.randrange(LARGURA - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.velocidade_y = random.randrange(2, 6)

class Tiro(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 15))
        self.image.fill(AMARELO)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.velocidade = -10

    def update(self):
        self.rect.y += self.velocidade
        if self.rect.bottom < 0:
            self.kill() # Remove da memória se sair da tela

class Explosao(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.set_colorkey(PRETO)
        pygame.draw.circle(self.image, AMARELO, (25, 25), 25)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.frame = 0

    def update(self):
        self.frame += 1
        # Efeito de diminuir a explosão até sumir
        if self.frame % 3 == 0:
            centro_antigo = self.rect.center
            tamanho = 50 - self.frame * 2
            if tamanho <= 0:
                self.kill()
            else:
                self.image = pygame.Surface((tamanho, tamanho))
                self.image.set_colorkey(PRETO)
                pygame.draw.circle(self.image, random.choice([AMARELO, VERMELHO]), (tamanho//2, tamanho//2), tamanho//2)
                self.rect = self.image.get_rect()
                self.rect.center = centro_antigo

class Estrela(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((2, 2))
        self.image.fill(BRANCO)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(LARGURA)
        self.rect.y = random.randrange(ALTURA)
        self.velocidade = random.randrange(1, 4)

    def update(self):
        self.rect.y += self.velocidade
        if self.rect.top > ALTURA:
            self.rect.y = random.randrange(-10, -5)
            self.rect.x = random.randrange(LARGURA)

# --- GRUPOS DE SPRITES ---
todos_sprites = pygame.sprite.Group()
grupo_inimigos = pygame.sprite.Group()
grupo_tiros = pygame.sprite.Group()
grupo_estrelas = pygame.sprite.Group()

# Criar Estrelas de Fundo
for i in range(50):
    estrela = Estrela()
    todos_sprites.add(estrela)
    grupo_estrelas.add(estrela)

# Criar Jogador
jogador = Jogador()
todos_sprites.add(jogador)

# Criar Inimigos Iniciais
for i in range(8):
    m = Inimigo()
    todos_sprites.add(m)
    grupo_inimigos.add(m)

# --- VARIÁVEIS DO JOGO ---
rodando = True
estado = "MENU" # MENU, JOGANDO, GAMEOVER
pontos = 0

# --- LOOP PRINCIPAL ---
while rodando:
    relogio.tick(60) # 60 FPS

    # 1. EVENTOS
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        
        # Controles de Menu e Tiro
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                if estado == "JOGANDO":
                    jogador.atirar()
                elif estado == "MENU":
                    estado = "JOGANDO"
                    pontos = 0
                    jogador.vida = 100
                    # Reinicia Inimigos
                    grupo_inimigos.empty()
                    for i in range(8):
                        m = Inimigo()
                        todos_sprites.add(m)
                        grupo_inimigos.add(m)
                elif estado == "GAMEOVER":
                    estado = "MENU"

    # 2. ATUALIZAÇÃO E LÓGICA
    if estado == "JOGANDO":
        todos_sprites.update()

        # Colisão Tiro x Inimigo
        # O True, True significa que ambos somem
        acertos = pygame.sprite.groupcollide(grupo_inimigos, grupo_tiros, True, True)
        for acerto in acertos:
            pontos += 10
            expl = Explosao(acerto.rect.center)
            todos_sprites.add(expl)
            # Repor inimigo
            m = Inimigo()
            todos_sprites.add(m)
            grupo_inimigos.add(m)

        # Colisão Inimigo x Jogador
        colisoes = pygame.sprite.spritecollide(jogador, grupo_inimigos, True)
        for colisao in colisoes:
            jogador.vida -= 20
            expl = Explosao(colisao.rect.center)
            todos_sprites.add(expl)
            m = Inimigo()
            todos_sprites.add(m)
            grupo_inimigos.add(m)
            
            if jogador.vida <= 0:
                estado = "GAMEOVER"
    
    elif estado == "MENU" or estado == "GAMEOVER":
        # Continua animando só as estrelas no fundo
        grupo_estrelas.update()

    # 3. DESENHO
    tela.fill(PRETO)
    
    # Desenha as estrelas no fundo (mesmo no menu)
    grupo_estrelas.draw(tela)

    if estado == "MENU":
        titulo = fonte_titulo.render("DEFENSORES", True, VERDE_NEON)
        subtitulo = fonte_titulo.render("DA GALÁXIA", True, VERDE_NEON)
        start = fonte_texto.render("Aperte ESPAÇO para começar", True, BRANCO)
        
        tela.blit(titulo, (LARGURA/2 - titulo.get_width()/2, 150))
        tela.blit(subtitulo, (LARGURA/2 - subtitulo.get_width()/2, 220))
        tela.blit(start, (LARGURA/2 - start.get_width()/2, 400))
        
        # Desenha a nave de demonstração
        tela.blit(pygame.transform.scale(jogador.image, (100, 80)), (LARGURA/2 - 50, 300))

    elif estado == "JOGANDO":
        todos_sprites.draw(tela)
        
        # Interface (HUD)
        placar = fonte_texto.render(f"Pontos: {pontos}", True, BRANCO)
        tela.blit(placar, (10, 10))
        
        # Barra de Vida
        pygame.draw.rect(tela, VERMELHO, [LARGURA - 110, 10, 100, 20])
        pygame.draw.rect(tela, VERDE_NEON, [LARGURA - 110, 10, jogador.vida, 20])
        pygame.draw.rect(tela, BRANCO, [LARGURA - 110, 10, 100, 20], 2) # Borda

    elif estado == "GAMEOVER":
        gameover_txt = fonte_titulo.render("GAME OVER", True, VERMELHO)
        pontos_txt = fonte_texto.render(f"Pontuação Final: {pontos}", True, BRANCO)
        restart_txt = fonte_texto.render("Aperte ESPAÇO para Voltar", True, BRANCO)
        
        tela.blit(gameover_txt, (LARGURA/2 - gameover_txt.get_width()/2, 200))
        tela.blit(pontos_txt, (LARGURA/2 - pontos_txt.get_width()/2, 300))
        tela.blit(restart_txt, (LARGURA/2 - restart_txt.get_width()/2, 400))

    pygame.display.flip()

pygame.quit()