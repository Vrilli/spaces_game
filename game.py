import pygame
import random
import math

pygame.init()

# Constantes
ANCHO = 800
ALTO = 600
FPS = 60
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 100, 255)
AMARILLO = (255, 255, 0)
MORADO = (150, 0, 255)

# Configurar pantalla
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Space Defender")
reloj = pygame.time.Clock()

# Variables globales del juego
puntuacion = 0
vidas = 5
nivel = 1
juego_activo = False
en_menu = True

# ==================== FUNCIONES PERSONALIZADAS ====================

def dibujar_texto(superficie, texto, tamaño, x, y, color=BLANCO):
    """Dibuja texto en la pantalla en una posición específica"""
    fuente = pygame.font.Font(None, tamaño)
    texto_superficie = fuente.render(texto, True, color)
    texto_rect = texto_superficie.get_rect()
    texto_rect.midtop = (x, y)
    superficie.blit(texto_superficie, texto_rect)

def dibujar_barra_vida(superficie, x, y, porcentaje):
    """Dibuja una barra de vida con porcentaje"""
    ancho_barra = 100
    alto_barra = 10
    borde = 2
    relleno = (porcentaje / 100) * ancho_barra
    
    borde_rect = pygame.Rect(x, y, ancho_barra, alto_barra)
    relleno_rect = pygame.Rect(x, y, relleno, alto_barra)
    
    if porcentaje > 60:
        color = VERDE
    elif porcentaje > 30:
        color = AMARILLO
    else:
        color = ROJO
    
    pygame.draw.rect(superficie, color, relleno_rect)
    pygame.draw.rect(superficie, BLANCO, borde_rect, borde)

def calcular_distancia(x1, y1, x2, y2):
    """Calcula la distancia entre dos puntos"""
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def crear_enemigo(tipo='normal'):
    """Crea un enemigo según el tipo especificado"""
    enemigo = {
        'x': random.randint(50, ANCHO - 50),
        'y': random.randint(-100, -40),
        'velocidad': random.randint(1, 4),
        'tipo': tipo,
        'vida': 1,
        'tamaño': 30
    }
    
    if tipo == 'fuerte':
        enemigo['velocidad'] = 2
        enemigo['vida'] = 3
        enemigo['tamaño'] = 45
        enemigo['color'] = ROJO
    elif tipo == 'rapido':
        enemigo['velocidad'] = 6
        enemigo['vida'] = 1
        enemigo['tamaño'] = 20
        enemigo['color'] = AMARILLO
    else:
        enemigo['color'] = MORADO
    
    return enemigo

def crear_power_up():
    """Crea un power-up aleatorio"""
    tipos = ['vida', 'escudo', 'disparo_triple']
    return {
        'x': random.randint(50, ANCHO - 50),
        'y': -30,
        'velocidad': 3,
        'tipo': random.choice(tipos)
    }

def dibujar_jugador(superficie, jugador):
    """Dibuja la nave del jugador"""
    # Cuerpo de la nave
    puntos = [
        (jugador['x'], jugador['y'] - 20),
        (jugador['x'] - 20, jugador['y'] + 20),
        (jugador['x'] + 20, jugador['y'] + 20)
    ]
    pygame.draw.polygon(superficie, AZUL, puntos)
    
    # Efectos del escudo
    if jugador.get('escudo', 0) > 0:
        pygame.draw.circle(superficie, VERDE, (jugador['x'], jugador['y']), 35, 2)

def dibujar_enemigo(superficie, enemigo):
    """Dibuja un enemigo según su tipo"""
    if enemigo['tipo'] == 'fuerte':
        # Enemigo cuadrado grande
        rect = pygame.Rect(enemigo['x'] - enemigo['tamaño']//2, 
                          enemigo['y'] - enemigo['tamaño']//2,
                          enemigo['tamaño'], enemigo['tamaño'])
        pygame.draw.rect(superficie, enemigo['color'], rect)
    elif enemigo['tipo'] == 'rapido':
        # Enemigo pequeño y rápido
        pygame.draw.circle(superficie, enemigo['color'], 
                         (int(enemigo['x']), int(enemigo['y'])), 
                         enemigo['tamaño']//2)
    else:
        # Enemigo normal
        puntos = [
            (enemigo['x'], enemigo['y'] + 15),
            (enemigo['x'] - 15, enemigo['y'] - 15),
            (enemigo['x'] + 15, enemigo['y'] - 15)
        ]
        pygame.draw.polygon(superficie, enemigo['color'], puntos)

def dibujar_power_up(superficie, power_up):
    """Dibuja un power-up según su tipo"""
    if power_up['tipo'] == 'vida':
        pygame.draw.circle(superficie, ROJO, (int(power_up['x']), int(power_up['y'])), 10)
        pygame.draw.circle(superficie, BLANCO, (int(power_up['x']), int(power_up['y'])), 10, 2)
    elif power_up['tipo'] == 'escudo':
        pygame.draw.circle(superficie, VERDE, (int(power_up['x']), int(power_up['y'])), 12, 3)
    else:
        pygame.draw.rect(superficie, AMARILLO, 
                        (power_up['x']-10, power_up['y']-10, 20, 20))

def mostrar_menu_principal():
    """Muestra el menú principal del juego"""
    pantalla.fill(NEGRO)
    dibujar_texto(pantalla, "SPACE DEFENDER", 64, ANCHO // 2, 100, AZUL)
    dibujar_texto(pantalla, "Presiona ESPACIO para jugar", 36, ANCHO // 2, 250)
    dibujar_texto(pantalla, "Controles:", 32, ANCHO // 2, 320)
    dibujar_texto(pantalla, "Flechas - Mover", 24, ANCHO // 2, 360)
    dibujar_texto(pantalla, "ESPACIO - Disparar", 24, ANCHO // 2, 390)
    dibujar_texto(pantalla, "ESC - Salir", 24, ANCHO // 2, 420)
    
    # Decoración
    for i in range(20):
        x = random.randint(0, ANCHO)
        y = random.randint(0, ALTO)
        pygame.draw.circle(pantalla, BLANCO, (x, y), 1)

def mostrar_game_over():
    """Muestra la pantalla de Game Over"""
    pantalla.fill(NEGRO)
    dibujar_texto(pantalla, "GAME OVER", 64, ANCHO // 2, 150, ROJO)
    dibujar_texto(pantalla, f"Puntuación Final: {puntuacion}", 36, ANCHO // 2, 250, AMARILLO)
    dibujar_texto(pantalla, f"Nivel Alcanzado: {nivel}", 32, ANCHO // 2, 300)
    dibujar_texto(pantalla, "Presiona ESPACIO para volver al menú", 28, ANCHO // 2, 400)

def actualizar_balas(balas):
    """Actualiza la posición de todas las balas"""
    for bala in balas[:]:
        bala['y'] -= bala['velocidad']
        if bala['y'] < 0:
            balas.remove(bala)

def actualizar_enemigos(enemigos):
    """Actualiza la posición de todos los enemigos"""
    global vidas, juego_activo
    
    for enemigo in enemigos[:]:
        enemigo['y'] += enemigo['velocidad']
        if enemigo['y'] > ALTO:
            enemigos.remove(enemigo)
            vidas -= 1
            if vidas <= 0:
                juego_activo = False

def actualizar_power_ups(power_ups):
    """Actualiza la posición de los power-ups"""
    for power_up in power_ups[:]:
        power_up['y'] += power_up['velocidad']
        if power_up['y'] > ALTO:
            power_ups.remove(power_up)

def detectar_colisiones_balas(balas, enemigos):
    """Detecta colisiones entre balas y enemigos"""
    global puntuacion
    
    for bala in balas[:]:
        for enemigo in enemigos[:]:
            if calcular_distancia(bala['x'], bala['y'], 
                                 enemigo['x'], enemigo['y']) < enemigo['tamaño']:
                enemigo['vida'] -= 1
                if bala in balas:
                    balas.remove(bala)
                
                if enemigo['vida'] <= 0:
                    enemigos.remove(enemigo)
                    if enemigo['tipo'] == 'fuerte':
                        puntuacion += 30
                    elif enemigo['tipo'] == 'rapido':
                        puntuacion += 20
                    else:
                        puntuacion += 10
                break

def detectar_colisiones_jugador(jugador, enemigos):
    """Detecta colisiones entre el jugador y enemigos"""
    global vidas, juego_activo
    
    for enemigo in enemigos[:]:
        if calcular_distancia(jugador['x'], jugador['y'], 
                             enemigo['x'], enemigo['y']) < 30:
            if jugador.get('escudo', 0) > 0:
                jugador['escudo'] -= 1
            else:
                vidas -= 1
                if vidas <= 0:
                    juego_activo = False
            enemigos.remove(enemigo)

def detectar_power_ups(jugador, power_ups):
    """Detecta cuando el jugador recoge power-ups"""
    global vidas
    
    for power_up in power_ups[:]:
        if calcular_distancia(jugador['x'], jugador['y'], 
                             power_up['x'], power_up['y']) < 25:
            if power_up['tipo'] == 'vida':
                vidas = min(vidas + 1, 5)
            elif power_up['tipo'] == 'escudo':
                jugador['escudo'] = jugador.get('escudo', 0) + 3
            elif power_up['tipo'] == 'disparo_triple':
                jugador['disparo_triple'] = 100
            power_ups.remove(power_up)

def generar_enemigos_por_nivel():
    """Genera enemigos según el nivel actual"""
    enemigos = []
    cant_normales = 3 + nivel
    cant_fuertes = nivel // 2
    cant_rapidos = nivel // 3
    
    for _ in range(cant_normales):
        enemigos.append(crear_enemigo('normal'))
    for _ in range(cant_fuertes):
        enemigos.append(crear_enemigo('fuerte'))
    for _ in range(cant_rapidos):
        enemigos.append(crear_enemigo('rapido'))
    
    return enemigos

def reiniciar_juego():
    """Reinicia todas las variables del juego"""
    global puntuacion, vidas, nivel, juego_activo, en_menu
    puntuacion = 0
    vidas = 3
    nivel = 1
    juego_activo = True
    en_menu = False

# ==================== JUEGO PRINCIPAL ====================

def main():
    global puntuacion, vidas, nivel, juego_activo, en_menu
    
    ejecutando = True
    
    # Inicializar jugador
    jugador = {
        'x': ANCHO // 2,
        'y': ALTO - 50,
        'velocidad': 5,
        'escudo': 0,
        'disparo_triple': 0
    }
    
    balas = []
    enemigos = []
    power_ups = []
    
    contador_enemigos = 0
    contador_power_ups = 0
    contador_disparo = 0
    
    while ejecutando:
        reloj.tick(FPS)
        
        # Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    ejecutando = False
                
                if evento.key == pygame.K_SPACE:
                    if en_menu:
                        reiniciar_juego()
                        enemigos = generar_enemigos_por_nivel()
                    elif not juego_activo:
                        en_menu = True
                    elif juego_activo and contador_disparo == 0:
                        # Disparo normal
                        if jugador.get('disparo_triple', 0) > 0:
                            balas.append({'x': jugador['x'], 'y': jugador['y'], 'velocidad': 10})
                            balas.append({'x': jugador['x'] - 15, 'y': jugador['y'], 'velocidad': 10})
                            balas.append({'x': jugador['x'] + 15, 'y': jugador['y'], 'velocidad': 10})
                            jugador['disparo_triple'] -= 1
                        else:
                            balas.append({'x': jugador['x'], 'y': jugador['y'], 'velocidad': 10})
                        contador_disparo = 15
        
        if en_menu:
            mostrar_menu_principal()
        elif not juego_activo:
            mostrar_game_over()
        else:
            # Lógica del juego
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_LEFT] and jugador['x'] > 30:
                jugador['x'] -= jugador['velocidad']
            if teclas[pygame.K_RIGHT] and jugador['x'] < ANCHO - 30:
                jugador['x'] += jugador['velocidad']
            if teclas[pygame.K_UP] and jugador['y'] > 30:
                jugador['y'] -= jugador['velocidad']
            if teclas[pygame.K_DOWN] and jugador['y'] < ALTO - 30:
                jugador['y'] += jugador['velocidad']
            
            # Cooldown de disparo
            if contador_disparo > 0:
                contador_disparo -= 1
            
            # Actualizar elementos
            actualizar_balas(balas)
            actualizar_enemigos(enemigos)
            actualizar_power_ups(power_ups)
            
            # Detectar colisiones
            detectar_colisiones_balas(balas, enemigos)
            detectar_colisiones_jugador(jugador, enemigos)
            detectar_power_ups(jugador, power_ups)
            
            # Generar nuevos enemigos
            contador_enemigos += 1
            if contador_enemigos > 120 - (nivel * 5):
                tipo = random.choice(['normal', 'normal', 'fuerte', 'rapido'])
                enemigos.append(crear_enemigo(tipo))
                contador_enemigos = 0
            
            # Generar power-ups
            contador_power_ups += 1
            if contador_power_ups > 400:
                power_ups.append(crear_power_up())
                contador_power_ups = 0
            
            # Subir de nivel
            if puntuacion > nivel * 200:
                nivel += 1
            
            # Dibujar
            pantalla.fill(NEGRO)
            
            # Estrellas de fondo
            for i in range(50):
                x = (i * 37) % ANCHO
                y = (i * 23 + pygame.time.get_ticks() // 10) % ALTO
                pygame.draw.circle(pantalla, BLANCO, (x, y), 1)
            
            # Dibujar jugador
            dibujar_jugador(pantalla, jugador)
            
            # Dibujar balas
            for bala in balas:
                pygame.draw.circle(pantalla, AMARILLO, (int(bala['x']), int(bala['y'])), 4)
            
            # Dibujar enemigos
            for enemigo in enemigos:
                dibujar_enemigo(pantalla, enemigo)
            
            # Dibujar power-ups
            for power_up in power_ups:
                dibujar_power_up(pantalla, power_up)
            
            # HUD
            dibujar_texto(pantalla, f"Puntos: {puntuacion}", 28, 70, 10)
            dibujar_texto(pantalla, f"Nivel: {nivel}", 28, ANCHO - 70, 10)
            dibujar_texto(pantalla, f"Vidas: {vidas}", 28, ANCHO // 2, 10)
            
            if jugador.get('escudo', 0) > 0:
                dibujar_texto(pantalla, f"Escudo: {jugador['escudo']}", 24, 100, 45, VERDE)
            
            if jugador.get('disparo_triple', 0) > 0:
                dibujar_texto(pantalla, f"Triple: {jugador['disparo_triple']}", 24, ANCHO - 100, 45, AMARILLO)
        
        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()