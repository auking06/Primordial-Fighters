import pygame

janela = pygame.display.set_mode([735, 412])
imagem_fundo = pygame.image.load("b81d3467-79c5-4846-8161-4766678addb3.jpg")
pygame.display.set_caption("Primordial Fighters")

clock = pygame.time.Clock()

class Vilao(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.idle2_sprites = []
        self.correr2_sprites = []
        self.attack2_sprites = []
        self.virado_para_esquerda2 = False
        for c in range(1, 5):
            imagem2 = pygame.image.load(f"1000{c}.png")
            imagem2 = pygame.transform.scale(imagem2, (536// 6, 495//6))
            self.attack2_sprites.append(imagem2) 

        for c in range(1, 11):
            imagem2 = pygame.image.load(f"2000{c}.png")
            imagem2 = pygame.transform.scale(imagem2, (536//6, 495//6))
            self.idle2_sprites.append(imagem2)

        for c in range(1, 11):
            imagem2 = pygame.image.load(f"3000{c}.png")
            imagem2 = pygame.transform.scale(imagem2, (536//6, 495//6))
            self.correr2_sprites.append(imagem2)

        self.velocidade = 5
        self.direcao = 0  # 0 = parado, -1 = esquerda, 1 = direita
        self.atual = 0
        self.sprites = self.idle2_sprites
        imagem2 = self.sprites[self.atual]
        self.tipo_animacao = "idle2"

        if self.virado_para_esquerda2:
            imagem2 = pygame.transform.flip(imagem2, True, False)

        self.image = imagem2

        self.rect = self.image.get_rect()
        self.rect.topleft = 400, 250
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

        self.animar = False 
        
        self.contador_frames = 0 
        self.vida = 100
        self.hit_aplicado = False

    def atacar2(self):
        self.tipo_animacao = "attack2"
        self.sprites = self.attack2_sprites
        self.atual = 0

    def correr2(self, direcao):
        self.tipo_animacao = "correr2"
        self.sprites = self.correr2_sprites
        self.atual = 0
        self.direcao = direcao

        if direcao < 0:
            self.virado_para_esquerda2 = True
        else:
            self.virado_para_esquerda2 = False
    def update(self):
        self.contador_frames += 1
        if self.contador_frames >= 2:  #velocidade
            self.contador_frames = 0
            self.atual += 1
            if self.atual >= len(self.sprites):
                self.atual = 0
                if self.tipo_animacao == "attack2":
                    # voltar a respirar kkkkjkj 
                    self.hit_aplicado = False
                    self.tipo_animacao = "idle2"
                    self.sprites = self.idle2_sprites
        imagem2 = self.sprites[int(self.atual)]
        
        if self.virado_para_esquerda2:
            imagem2 = pygame.transform.flip(imagem2, True, False)

        self.image = imagem2

        if self.tipo_animacao == "correr2":
            novo_rect = self.rect.move(self.velocidade * self.direcao, 0)

            if novo_rect.colliderect(perso.rect):
                 if self.direcao > 0:
                    self.rect.right = perso.rect.left
                 else:
                    self.rect.left = perso.rect.right
            else:
                self.rect = novo_rect

        if self.tipo_animacao == "attack2" and self.atual == len(self.sprites) - 1:
            self.hit_aplicado = False  # pronto para novo hit
        
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

class Personagens(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.attack_sprites = [] 
        self.attack3_sprites = []
        self.idle_sprites = []
        self.correr_sprites = []
        self.defender_sprites = []
        self.virado_para_esquerda = False

        for i in range(1, 10):
            imagem = pygame.image.load(f"000{i}.png")
            imagem = pygame.transform.scale(imagem, (536//6, 495//6))
            self.attack_sprites.append(imagem)
        for i in range(13, 19):
            imagem = pygame.image.load(f"00{i}.png")
            imagem = pygame.transform.scale(imagem, (536//6, 495//6))
            self.attack3_sprites.append(imagem)

        for i in range(1, 8):
            imagem = pygame.image.load(f"00{i}.png")
            imagem = pygame.transform.scale(imagem, (536//6, 495//6))
            self.idle_sprites.append(imagem)

        for i in range(7, 13):
            imagem = pygame.image.load(f"5000{i}.png")
            imagem = pygame.transform.scale(imagem, (536//6, 495//6))
            self.defender_sprites.append(imagem)

        for i in range(1, 9):
            imagem = pygame.image.load(f"4000{i}.png")
            imagem = pygame.transform.scale(imagem, (536//6, 495//6))
            self.correr_sprites.append(imagem)

        self.velocidade = 5
        self.direcao = 0  
        self.atual = 0
        self.sprites = self.idle_sprites 
        imagem = self.sprites[self.atual]

        if self.virado_para_esquerda:
            imagem = pygame.transform.flip(imagem, True, False)

        self.image = imagem

        self.rect = self.image.get_rect()
        self.rect.topleft = 200, 250 
        
        self.rect.x = max(0, min(self.rect.x, 735 - self.image.get_width()))

        self.animar = False 
        self.tipo_animacao = "idle"
        self.contador_frames = 0 
        self.vida = 100 
        self.hit_aplicado = False

    def atacar(self):
        self.tipo_animacao = "attack"
        self.sprites = self.attack_sprites
        self.atual = 0 

    def atacar3(self):
        self.tipo_animacao = "attack3"
        self.sprites = self.attack3_sprites
        self.atual = 0 

    def defender(self):
        self.tipo_animacao = "defender"
        self.sprites = self.defender_sprites
        self.atual = 0

    def correr(self, direcao):
        self.tipo_animacao = "correr"
        self.sprites = self.correr_sprites
        self.atual = 0
        self.direcao = direcao 
        self.virado_para_esquerda = direcao < 0

    def update(self):
        self.contador_frames += 1
        if self.contador_frames >= 3: 
            self.atual += 1
            self.contador_frames = 0
            if self.atual >= len(self.sprites):
                self.atual = 0
                if self.tipo_animacao in ["attack", "attack3"]:
                    self.hit_aplicado = False
                    self.tipo_animacao = "idle"
                    self.sprites = self.idle_sprites


        imagem = self.sprites[int(self.atual)]

        if self.virado_para_esquerda:
            imagem = pygame.transform.flip(imagem, True, False)

        self.image = imagem

        if self.tipo_animacao == "correr":
            
            novo_rect = self.rect.move(self.velocidade * self.direcao, 0)

            if novo_rect.colliderect(perso2.rect):
                 if self.direcao > 0: 
                    self.rect.right = perso2.rect.left
                 else: 
                    
                    self.rect.left = perso2.rect.right
            else:
        
                self.rect = novo_rect

        if self.tipo_animacao == "attack" and self.atual == len(self.sprites) - 1:
            self.hit_aplicado = False  # pronto para novo hit
        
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
            elif events.key == pygame.K_r:
                perso.atacar3() 
            elif events.key == pygame.K_w:
                perso.defender()
            elif events.key == pygame.K_d:
                perso.correr(1)
            elif events.key == pygame.K_a:
                perso.correr(-1) 
            elif events.key == pygame.K_UP:
                perso2.atacar2()
            elif events.key == pygame.K_RIGHT:
                perso2.correr2(1)
            elif events.key == pygame.K_LEFT:
                perso2.correr2(-1) 

        elif events.type == pygame.KEYUP:
            if events.key in [pygame.K_d, pygame.K_a]:
                perso.direcao = 0
                perso.tipo_animacao = "idle"
                perso.sprites = perso.idle_sprites 
                perso.atual = 0

            if events.key in [pygame.K_RIGHT, pygame.K_LEFT]:
                perso2.direcao = 0
                perso2.tipo_animacao = "idle2"
                perso2.sprites = perso2.idle2_sprites 
                perso2.atual= 0

    todas_as_sprites.update()

    
    attack_rect = perso.rect.copy()
    attack_rect.width += 20
    if perso.virado_para_esquerda:
        attack_rect.x -= 20
    else:
        attack_rect.x += 0

    attack_rect_vilao = perso2.rect.copy()
    attack_rect_vilao.width += 20
    if perso2.virado_para_esquerda2:
        attack_rect_vilao.x -= 20
    else:
        attack_rect_vilao.x += 0

    if perso.tipo_animacao.startswith("attack") and 3 <= perso.atual <= 6 and not perso.hit_aplicado:
        if attack_rect.colliderect(perso2.rect):
            perso2.vida -= 10
            perso.hit_aplicado = True
            print("Vilão levou dano. Vida:", perso2.vida)

    if perso2.tipo_animacao.startswith("attack2") and 3 <= perso2.atual <= 6 and not perso2.hit_aplicado:
        if attack_rect_vilao.colliderect(perso.rect):
            perso.vida -= 10
            perso2.hit_aplicado = True
            print("Herói levou dano. Vida:", perso.vida)

    janela.blit(imagem_fundo, (0, 0))
    todas_as_sprites.draw(janela)

    pygame.draw.rect(janela, (255, 0, 0), (50, 30, 100, 10))
    pygame.draw.rect(janela, (0, 255, 0), (50, 30, perso.vida, 10))
    pygame.draw.rect(janela, (255, 0, 0), (585, 30, 100, 10))
    pygame.draw.rect(janela, (0, 255, 0), (585, 30, perso2.vida, 10))

    pygame.draw.rect(janela, (255, 0, 0), perso.rect, 1)
    pygame.draw.rect(janela, (0, 255, 0), perso2.rect, 1)
    pygame.draw.rect(janela, (0, 0, 255), attack_rect, 1)
    pygame.draw.rect(janela, (255, 255, 0), attack_rect_vilao, 1)


    pygame.display.update()

