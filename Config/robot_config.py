
# ChessBot - Configuración del robot

# Longitud de los segmentos (milímetros)
ARM_LENGTH_1 = 180
ARM_LENGTH_2 = 180

# Ángulos iniciales
INITIAL_ANGLE_1 = 45
INITIAL_ANGLE_2 = 45

# Límites de movimiento
MIN_ANGLE_1 = -90
MAX_ANGLE_1 = 180

MIN_ANGLE_2 = -150
MAX_ANGLE_2 = 150

# Incremento de los controles
ANGLE_STEP = 5

# Dimensiones del tablero
BOARD_SIZE = 240
SQUARE_SIZE = 30

# Posición del tablero en el sistema de referencia del robot (mm).
# (0, 0) es la proyección cenital de la base del brazo. A1 es la esquina
# inferior izquierda vista desde las blancas; las filas avanzan en +Y.
BOARD_ORIGIN_X = -110
BOARD_ORIGIN_Y = 100

# Una casilla no se considera útil si se alcanza sólo en el límite físico.
REACH_SAFETY_MARGIN = 15

# Ventana
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

# Simulación
ARM_SCALE = 0.9
