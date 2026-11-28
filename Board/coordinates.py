"""Conversión entre nomenclatura ajedrecística y coordenadas del robot."""

from Config.robot_config import BOARD_ORIGIN_X, BOARD_ORIGIN_Y, SQUARE_SIZE

FILES = "ABCDEFGH"
RANKS = range(1, 9)


def square_name(file_index, rank_index):
    """Devuelve, por ejemplo, ``A1`` para los índices 0, 0."""
    return f"{FILES[file_index]}{rank_index + 1}"


def square_center(file_index, rank_index):
    """Centro de una casilla en mm, en el plano cenital del robot."""
    return (
        BOARD_ORIGIN_X + (file_index + 0.5) * SQUARE_SIZE,
        BOARD_ORIGIN_Y + (rank_index + 0.5) * SQUARE_SIZE,
    )


def square_from_name(name):
    """Devuelve los índices (columna, fila) de una casilla como ``E4``."""
    name = name.upper()
    if len(name) != 2 or name[0] not in FILES or name[1] not in "12345678":
        raise ValueError(f"Casilla inválida: {name!r}")
    return FILES.index(name[0]), int(name[1]) - 1
