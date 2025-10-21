import pygame

janela = pygame.display.set_mode([735, 412])
imagem_fundo = pygame.image.load("b81d3467-79c5-4846-8161-4766678addb3.jpg")
pygame.display.set_caption("Primordial Fighters")

clock = pygame.time.Clock()

class Vilao(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.jump2_sprites = []
        self.correr2_sprites = []
        self.virado_para_esquerda2 = False

        for c in range(9):
            imagem2 = pygame.image.load(f"Jump__0{c}.png")
            imagem2 = pygame.transform.scale(imagem2, (536//4, 495//4))
            self.jump2_sprites.append(imagem2)

        for c in range(1, 9):
            imagem2 = pygame.image.load(f"Run__0{c}.png")
            imagem2 = pygame.transform.scale(imagem2, (536//4, 495//4))
            self.correr2_sprites.append(imagem2)

        self.velocidade = 5
        self.direcao = 0  # 0 = parado, -1 = esquerda, 1 = direita
        self.atual = 0
        self.sprites = self.correr2_sprites
        imagem2 = self.sprites[self.atual]

        if self.virado_para_esquerda2:
            imagem2 = pygame.transform.flip(imagem2, True, False)

        self.image = imagem2

        self.rect = self.image.get_rect()
        self.rect.topleft = 400, 250
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

        self.animar = False 
        self.tipo_animacao = "jump2"
        self.contador_frames = 0 

    def jump2(self):
        self.animar = True
        self.tipo_animacao = "jump2"
        self.sprites = self.jump2_sprites
        self.atual = 0 
    def correr2(self, direcao):
        self.animar = True
        self.tipo_animacao = "correr2"
        self.sprites = self.correr2_sprites
        self.atual = 0
        self.direcao = direcao

        if direcao < 0:
            self.virado_para_esquerda2 = True
        else:
            self.virado_para_esquerda2 = False
    def update(self):
        if self.animar:
            self.contador_frames += 1
            if self.contador_frames >= 1: 
                self.atual += 1
                self.contador_frames = 0
                if self.atual >= len(self.sprites):
                    self.atual = 0
                    if self.tipo_animacao != "correr2":
                        self.animar = False

        imagem2 = self.sprites[int(self.atual)]

        if self.virado_para_esquerda2:
            imagem2 = pygame.transform.flip(imagem2, True, False)

        self.image = imagem2

        if self.tipo_animacao == "correr2":
            novo_rect = self.rect.move(self.velocidade * self.direcao, 0)

            # Checar colisão com personagem 1
            if not novo_rect.colliderect(perso.rect):
                self.rect = novo_rect

        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

class Personagens(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.attack_sprites = []
        self.jump_sprites = []
        self.correr_sprites = []
        self.virado_para_esquerda = False

        for i in range(10):
            imagem = pygame.image.load(f"Attack__00{i}.png")
            imagem = pygame.transform.scale(imagem, (536//4, 495//4))
            self.attack_sprites.append(imagem)

        for i in range(10):
            imagem = pygame.image.load(f"Jump__00{i}.png")
            imagem = pygame.transform.scale(imagem, (536//4, 495//4))
            self.jump_sprites.append(imagem)

        for i in range(10):
            imagem = pygame.image.load(f"Run__00{i}.png")
            imagem = pygame.transform.scale(imagem, (536//4, 495//4))
            self.correr_sprites.append(imagem)

        self.velocidade = 5
        self.direcao = 0  # 0 = parado, -1 = esquerda, 1 = direita
        self.atual = 0
        self.sprites = self.attack_sprites 
        imagem = self.sprites[self.atual]

        if self.virado_para_esquerda:
            imagem = pygame.transform.flip(imagem, True, False)

        self.image = imagem

        self.rect = self.image.get_rect()
        self.rect.topleft = 200, 250 
        
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

        self.animar = False 
        self.tipo_animacao = "attack"
        self.contador_frames = 0 

    def atacar(self):
        self.animar = True
        self.tipo_animacao = "attack"
        self.sprites = self.attack_sprites
        self.atual = 0

    def jump(self):
        self.animar = True
        self.tipo_animacao = "jump"
        self.sprites = self.jump_sprites
        self.atual = 0 
    def correr(self, direcao):
        self.animar = True
        self.tipo_animacao = "correr"
        self.sprites = self.correr_sprites
        self.atual = 0
        self.direcao = direcao

        if direcao < 0:
            self.virado_para_esquerda = True
        else:
            self.virado_para_esquerda = False
    def update(self):
        if self.animar:
            self.contador_frames += 1
            if self.contador_frames >= 1: 
                self.atual += 1
                self.contador_frames = 0
                if self.atual >= len(self.sprites):
                    self.atual = 0
                    if self.tipo_animacao != "correr":
                        self.animar = False

        imagem = self.sprites[int(self.atual)]

        if self.virado_para_esquerda:
            imagem = pygame.transform.flip(imagem, True, False)

        self.image = imagem

        if self.tipo_animacao == "correr":
            # Criar retângulo com o movimento que vai tentar fazer
            novo_rect = self.rect.move(self.velocidade * self.direcao, 0)

            # Checar colisão com vilão
            if not novo_rect.colliderect(perso2.rect):
                self.rect = novo_rect

        # Limitar dentro da tela
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

todas_as_sprites = pygame.sprite.Group()
perso = Personagens()
perso2 = Vilao()
todas_as_sprites.add(perso, perso2)

loop = True 
while loop:

    clock.tick(30)

    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            loop = False

        elif events.type == pygame.KEYDOWN:
            if events.key == pygame.K_SPACE:
                perso.atacar()
            elif events.key == pygame.K_w:
                perso.jump()
            elif events.key == pygame.K_d:
                perso.correr(1)
            elif events.key == pygame.K_a:
                perso.correr(-1) 
            elif events.key == pygame.K_UP:
                perso2.jump2()
            elif events.key == pygame.K_RIGHT:
                perso2.correr2(1)
            elif events.key == pygame.K_LEFT:
                perso2.correr2(-1)

        elif events.type == pygame.KEYUP:
            if events.key in [pygame.K_d, pygame.K_a]:
                perso.animar = False
                perso.direcao = 0
            if events.key in [pygame.K_RIGHT, pygame.K_LEFT]:
                perso2.animar = False
                perso2.direcao = 0


    janela.blit(imagem_fundo, (0, 0))
    todas_as_sprites.draw(janela)
    todas_as_sprites.update()
    if pygame.sprite.collide_rect(perso, perso2):
        print() 
    pygame.display.update()

