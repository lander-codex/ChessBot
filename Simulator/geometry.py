
import math


def calculate_distance(x, y):
    """
    Calcula la distancia entre la base del brazo
    y un punto objetivo.
    """

    return math.sqrt(x ** 2 + y ** 2)


def is_reachable(x, y, length1, length2):
    """
    Comprueba si un punto está dentro del alcance
    físico del brazo.
    """

    distance = calculate_distance(x, y)

    max_reach = length1 + length2
    min_reach = abs(length1 - length2)

    return min_reach <= distance <= max_reach


def inverse_kinematics(x, y, length1, length2, elbow_up=True):
    """
    Calcula los ángulos necesarios para alcanzar
    una coordenada (x, y).

    Devuelve:
        (angle1, angle2) en grados.

    Si el punto no es alcanzable, devuelve None.
    """

    # Comprobar alcance
    if not is_reachable(x, y, length1, length2):
        return None

    # Calcular coseno del segundo ángulo
    cos_angle2 = (
        x ** 2 + y ** 2
        - length1 ** 2
        - length2 ** 2
    ) / (2 * length1 * length2)

    # Evitar pequeños errores de precisión
    cos_angle2 = max(-1.0, min(1.0, cos_angle2))

    # Calcular ángulo del codo
    angle2 = math.acos(cos_angle2)

    # Elegir configuración del codo
    if not elbow_up:
        angle2 = -angle2

    # Calcular ángulo del hombro
    angle1 = (
        math.atan2(y, x)
        - math.atan2(
            length2 * math.sin(angle2),
            length1 + length2 * math.cos(angle2)
        )
    )

    # Convertir a grados
    angle1 = math.degrees(angle1)
    angle2 = math.degrees(angle2)

    return angle1, angle2
