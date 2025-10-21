import pygame

import os 

diretorio_principal = os.path.dirname(__file__)
diretorio_imagens = os.path.join(diretorio_principal, 'imagensJogo')

janela = pygame.display.set_mode([735, 412])
imagem_fundo = pygame.image.load("b81d3467-79c5-4846-8161-4766678addb3.jpg")
pygame.display.set_caption("Primordial Fighters")

sprite_sheet = pygame.image.load(os.path.join(diretorio_imagens, 'Attack2.png')).convert_alpha

clock = pygame.time.Clock()

class Personagens(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.imagens_attack = []
        for i in range(4):
            img = sprite_sheet.subsurface((i * 32,0), (32,32))
            self.imagens_attack.append(img)
        
        self.index_lista = 0
        self.image = self.imagens_attack[self.index_lista]
        self.rect = self.image.get_rect()
        self.rect.center = (250,250)
    def update(self):
        if self.index_lista > 3:
            self.index_lista = 0
        self.index_lista += 0.25
        self.image = self.imagens_attack[int(self.index_lista)]
        
todas_as_sprites = pygame.sprite.Group()
perso = Personagens()
todas_as_sprites.add(perso)

loop = True 
while loop:

    clock.tick(30)

    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            loop = False 
        if events.type == pygame.KEYDOWN:
            if events.key == pygame.K_SPACE:
                perso.atacar()
        if events.type == pygame.KEYDOWN:
            if events.key == pygame.K_f:
                perso.jump()
        if events.type == pygame.KEYDOWN:
            if events.key == pygame.K_d:
                perso.correr()

    janela.blit(imagem_fundo, (0, 0))
    todas_as_sprites.draw(janela)
    todas_as_sprites.update()
    pygame.display.update()
