# 🚀 Space Defender

Un juego de acción espacial desarrollado con PyGame donde defiiendes la galaxia de oleadas infinitas de enemigos.

# 📌 Requisitos del Sistema
Python 3.6 o superior
PyGame 2.0.0 o superior

# 📋 Descripción del Proyecto

Space Defender es un juego de disparos vertical (shoot 'em up) donde controlas una nave espacial que debe destruir enemigos mientras esquiva ataques y recolecta power-ups. El juego aumenta progresivamente su dificultad con un sistema de niveles dinámico.


# ✨ Características Principales
🎮 Mecánicas de Juego

- Sistema de Vidas: Comienza con 5 vidas. Pierdes una vida si un enemigo te golpea o llega al fondo de la pantalla
- Sistema de Puntuación: Gana puntos destruyendo enemigos (10-30 puntos según el tipo)
- Niveles Progresivos: El juego se vuelve más difícil automáticamente al alcanzar 200 puntos por nivel
- Movimiento 360°: Control total de la nave en todas las direcciones

## 👾 Tipos de Enemigos

Enemigo Normal (Morado)

Velocidad: Media
Vida: 1 punto
Recompensa: 10 puntos

Enemigo Fuerte (Rojo)

Velocidad: Lenta
Vida: 3 puntos
Tamaño: Grande
Recompensa: 30 puntos

Enemigo Rápido (Amarillo)

Velocidad: Muy rápida
Vida: 1 punto
Tamaño: Pequeño
Recompensa: 20 puntos

## 💎 Power-Ups
El juego incluye tres tipos de power-ups que aparecen aleatoriamente:

❤️ Vida Extra (Rojo): Añade una vida adicional (máximo 5 vidas)
🛡️ Escudo (Verde): Proporciona 3 impactos de protección
⚡ Disparo Triple (Amarillo): Dispara tres proyectiles simultáneamente durante 100 disparos

## 📱 Menús y Pantallas

### Menú Principal

Instrucciones de control
Decoración espacial animada
Inicio del juego

### Pantalla de Juego

HUD con información de puntos, nivel y vidas
Indicadores de power-ups activos
Fondo espacial animado con estrellas

### Pantalla Game Over

Puntuación final
Nivel alcanzado
Opción de volver al menú

### 🎯 Controles
TeclaAcciónFlechasMover la nave en todas las direccionesESPACIODisparar / Iniciar juegoESCSalir del juego

## 🛠️ Requisitos

Python 3.7 o superior
PyGame 2.0 o superior

## 📦 Instalación

Clona este repositorio:
git clone [https://github.com/tu-usuario/space-defender.git](https://github.com/Vrilli/spaces_game.git)
cd space-defender
Instala las dependencias:
pip install pygame
Ejecuta el juego:
python game.py

## 🚀 Ejecución
Ejecuta el juego con el siguiente comando:
python space_defender.py

¡Disfruta defendiendo la galaxia! 🌌✨
