#juego de la serpiente con interfaz grafica



import pygame
import random   
#inicializar pygame
pygame.init()
#colores
blanco=(255,255,255)
negro=(0,0,0)
rojo=(255,0,0)
verde=(0,255,0)
#dimensiones de la pantalla
ancho=600
alto=400
pantalla=pygame.display.set_mode((ancho,alto))
#titulo
pygame.display.set_caption("Juego de la Serpiente")
#reloj para controlar la velocidad
reloj=pygame.time.Clock()
#tamaño de la serpiente
tamaño_serpiente=10
#funcion para dibujar la serpiente
def dibujar_serpiente(lista_serpiente):     
    for x in lista_serpiente:
        pygame.draw.rect(pantalla,verde,[x[0],x[1],tamaño_serpiente,tamaño_serpiente])
#funcion principal del juego

def juego():
    game_over=False
    game_close=False
    #posicion inicial de la serpiente
    x1=ancho/2
    y1=alto/2
    #cambio de posicion
    x1_cambio=0
    y1_cambio=0
    #lista para la serpiente
    lista_serpiente=[]
    largo_serpiente=1
    #posicion de la comida
    comida_x=round(random.randrange(0,ancho-tamaño_serpiente)/10.0)*10.0
    comida_y=round(random.randrange(0,alto-tamaño_serpiente)/10.0)*10.0

    while not game_over:
        while game_close:
            pantalla.fill(blanco)
            font_style = pygame.font.SysFont(None, 50)
            mesg = font_style.render("Perdiste! Presiona C-Continuar o Q-Salir", True, rojo)
            pantalla.blit(mesg, [ancho/6, alto/3])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        juego()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_cambio = -tamaño_serpiente
                    y1_cambio = 0
                elif event.key == pygame.K_RIGHT:
                    x1_cambio = tamaño_serpiente
                    y1_cambio = 0
                elif event.key == pygame.K_UP:
                    y1_cambio = -tamaño_serpiente
                    x1_cambio = 0
                elif event.key == pygame.K_DOWN:
                    y1_cambio = tamaño_serpiente
                    x1_cambio = 0

        if x1 >= ancho or x1 < 0 or y1 >= alto or y1 < 0:
            game_close = True

        x1 += x1_cambio
        y1 += y1_cambio
        pantalla.fill(blanco)
        pygame.draw.rect(pantalla, rojo, [comida_x, comida_y, tamaño_serpiente,
                                            tamaño_serpiente])
        cabeza_serpiente = []
        cabeza_serpiente.append(x1)
        cabeza_serpiente.append(y1)
        lista_serpiente.append(cabeza_serpiente)
        if len(lista_serpiente) > largo_serpiente:
            del lista_serpiente[0]
        for x in lista_serpiente[:-1]:
            if x == cabeza_serpiente:
                game_close = True
        dibujar_serpiente(lista_serpiente)
        pygame.display.update()

        if x1 == comida_x and y1 == comida_y:
            comida_x = round(random.randrange(0, ancho - tamaño_serpiente) / 10.0) * 10.0
            comida_y = round(random.randrange(0, alto - tamaño_serpiente) / 10.0) * 10.0
            largo_serpiente += 1
        reloj.tick(15)
    pygame.quit()
    quit()
juego()


