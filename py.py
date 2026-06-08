import pygame
import random
import math
import sys


pygame.init()


# ==========================
# CONFIGURAÇÕES
# ==========================


LARGURA = 1280
ALTURA = 720


tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Slenderman 2D")


clock = pygame.time.Clock()


fonte = pygame.font.SysFont("arial", 40)
fonte_grande = pygame.font.SysFont("arial", 60)


# ==========================
# IMAGENS
# ==========================


menu_img = pygame.image.load("menu.png").convert()


menu_img = pygame.transform.scale(
    menu_img,
    (LARGURA, ALTURA)
   
)


gameover_img = pygame.image.load("gameover.png")


arvore_img = pygame.image.load("arvore.png")
casa_img = pygame.image.load("casa.png")


pagina_imgs = [
    pygame.image.load("pagina1.png"),
]


# ==========================
# MENU
# ==========================


def menu():


    opcao = 0


    while True:


        tela.blit(menu_img, (0, 0))


        novo_cor = (255,255,0) if opcao == 0 else (255,255,255)
        sair_cor = (255,255,0) if opcao == 1 else (255,255,255)


        txt_novo = fonte.render("NOVO JOGO", True, novo_cor)
        txt_sair = fonte.render("SAIR", True, sair_cor)


        tela.blit(txt_novo, (LARGURA//2 - txt_novo.get_width()//2, 500))
        tela.blit(txt_sair, (LARGURA//2 - txt_sair.get_width()//2, 560))


        pygame.display.flip()


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:


                if evento.key == pygame.K_UP:
                    opcao = (opcao - 1) % 2


                if evento.key == pygame.K_DOWN:
                    opcao = (opcao + 1) % 2


                if evento.key == pygame.K_RETURN:


                    if opcao == 0:
                        return


                    pygame.quit()
                    sys.exit()
                    # ==========================
# TEXTO ESTILO UNDERTALE
# ==========================


def texto_undertale(texto):


    exibido = ""


    for letra in texto:


        exibido += letra


        tela.fill((0, 0, 0))


        render = fonte.render(exibido, True, (255,255,255))


        tela.blit(
            render,
            (
                LARGURA//2 - render.get_width()//2,
                ALTURA//2
            )
        )


        pygame.display.flip()


        pygame.time.delay(40)


    esperando = True


    while esperando:


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:
                esperando = False
                def perguntar_medo():
                 texto = " qual seu maior medo ? . . . "
    digitando = True


    while digitando:


        tela.fill((0,0,0))


        pergunta = fonte.render(
            "Qual seu maior medo?",
            True,
            (255,255,255)
        )


        resposta = fonte.render(
            texto,
            True,
            (255,255,0)
        )


        tela.blit(
            pergunta,
            (
                LARGURA//2 - pergunta.get_width()//2,
                250
            )
        )


        tela.blit(
            resposta,
            (
                LARGURA//2 - resposta.get_width()//2,
                350
            )
        )


        pygame.display.flip()


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:


                if evento.key == pygame.K_RETURN:
                    digitando = False


                elif evento.key == pygame.K_BACKSPACE:
                    texto = texto[:-1]


                else:
                    texto += evento.unicode


    return texto.strip()
def perguntar_medo():


    texto = ""


    digitando = True


    while digitando:


        tela.fill((0,0,0))


        pergunta = fonte.render(
            "Qual seu maior medo?",
            True,
            (255,255,255)
        )


        resposta = fonte.render(
            texto,
            True,
            (255,255,0)
        )


        tela.blit(
            pergunta,
            (
                LARGURA//2 - pergunta.get_width()//2,
                250
            )
        )


        tela.blit(
            resposta,
            (
                LARGURA//2 - resposta.get_width()//2,
                350
            )
        )


        pygame.display.flip()


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:


                if evento.key == pygame.K_RETURN:
                    digitando = False


                elif evento.key == pygame.K_BACKSPACE:
                    texto = texto[:-1]


                else:
                    texto += evento.unicode


    return texto.strip()
def definir_personagens(medo):


    medo = medo.lower()
   
    if medo == "israely":


        jogador = pygame.image.load(
            "Juan.png"
        ).convert_alpha()


        slender = pygame.image.load(
            "israelyexe.png"
        ).convert_alpha()


        frase = (
            "Ceará, chegou sua hora, "
            "muahaha!"
        )


    else:


        jogador = pygame.image.load(
            "israely.png"
        ).convert_alpha()


        slender = pygame.image.load(
            "Slender.png"
        ).convert_alpha()


        frase = (
            f"Mas, algo vai te assustar "
            f"ainda mais que {medo}..."
        )


    return jogador, slender, frase
def tela_frase(frase):


    esperando = True


    while esperando:


        tela.fill((0,0,0))


        texto = fonte.render(
            frase,
            True,
            (255,255,255)
        )


        tela.blit(
            texto,
            (
                LARGURA//2 - texto.get_width()//2,
                ALTURA//2
            )
        )


        pygame.display.flip()


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:
                esperando = False
                def tela_frase(frase):


                 esperando = True


    while esperando:


        tela.fill((0,0,0))


        texto = fonte.render(
            frase,
            True,
            (255,255,255)
        )


        tela.blit(
            texto,
            (
                LARGURA//2 - texto.get_width()//2,
                ALTURA//2
            )
        )


        pygame.display.flip()


        for evento in pygame.event.get():


            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


            if evento.type == pygame.KEYDOWN:
                esperando = False
                menu()


texto_undertale(
    "Olá..."
)


texto_undertale(
    "Antes de começarmos..."
)


medo = perguntar_medo()


jogador_img, slender_img, frase = definir_personagens(medo)


tela_frase(frase)
# ==========================
# MAPA
# ==========================


MAPA_LARGURA = 4000
MAPA_ALTURA = 4000


# Árvores
arvore = []


for i in range(40):


    x = random.randint(100, 3900)
    y = random.randint(100, 3900)


    arvore.append(
        pygame.Rect(x, y, 80, 80)
    )


# Casas
casas = []


for i in range(10):


    x = random.randint(100, 3900)
    y = random.randint(100, 3900)


    casas.append(
        pygame.Rect(x, y, 150, 150)
    )


# Páginas
paginas = []


for i in range(10):


    x = random.randint(100, 3900)
    y = random.randint(100, 3900)


    paginas.append({
        "rect": pygame.Rect(x, y, 50, 50),
        "img": random.choice(pagina_imgs)
    })


obstaculos = arvore + casas




def mover_jogador(jogador_rect, velocidade, obstaculos):


    teclas = pygame.key.get_pressed()


    antigo_x = jogador_rect.x
    antigo_y = jogador_rect.y


    if teclas[pygame.K_LEFT]:
        jogador_rect.x -= velocidade


    if teclas[pygame.K_RIGHT]:
        jogador_rect.x += velocidade


    if teclas[pygame.K_UP]:
        jogador_rect.y -= velocidade


    if teclas[pygame.K_DOWN]:
        jogador_rect.y += velocidade


    for obstaculo in obstaculos:


        if jogador_rect.colliderect(obstaculo):


            jogador_rect.x = antigo_x
            jogador_rect.y = antigo_y




def verificar_paginas(jogador_rect, paginas, paginas_coletadas):


    remover = []


    for pagina in paginas:


        if jogador_rect.colliderect(pagina["rect"]):


            remover.append(pagina)
            paginas_coletadas += 1


    for pagina in remover:
        paginas.remove(pagina)


    return paginas_coletadas




def desenhar_interface(paginas_coletadas):


    texto = fonte.render(
        f"Paginas: {paginas_coletadas}/10",
        True,
        (255,255,255)
    )


    tela.blit(texto, (20,20))




jogador_rect = pygame.Rect(
    200,
    200,
    64,
    64
)


paginas_coletadas = 0




rodando = True


while rodando:


    clock.tick(60)


    for evento in pygame.event.get():


        if evento.type == pygame.QUIT:
            rodando = False


    mover_jogador(
        jogador_rect,
        5,
        obstaculos
    )


    paginas_coletadas = verificar_paginas(
        jogador_rect,
        paginas,
        paginas_coletadas
    )


    tela.fill((25,25,25))


    for arvore in arvore:


        pygame.draw.rect(
            tela,
            (0,100,0),
            arvore
        )


    for casa in casas:


        pygame.draw.rect(
            tela,
            (120,80,40),
            casa
        )


    for pagina in paginas:


        tela.blit(
            pagina["img"],
            (
                pagina["rect"].x,
                pagina["rect"].y
            )
        )


    tela.blit(
        jogador_img,
        (
            jogador_rect.x,
            jogador_rect.y
        )
    )


    desenhar_interface(
        paginas_coletadas
    )


    pygame.display.flip()


pygame.quit()

