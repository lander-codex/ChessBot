"""Modelo físico, independiente de Pygame, de un tablero de 8 x 8."""

from Config.robot_config import BOARD_ORIGIN_X, BOARD_ORIGIN_Y, BOARD_SIZE, SQUARE_SIZE
from Board.coordinates import square_center, square_name


class ChessBoard:
    """Tablero alineado con los ejes XY del marco de referencia del robot."""

    files = 8
    ranks = 8

    def __init__(self, origin_x=BOARD_ORIGIN_X, origin_y=BOARD_ORIGIN_Y):
        self.origin_x = origin_x
        self.origin_y = origin_y
        self.size = BOARD_SIZE
        self.square_size = SQUARE_SIZE

    def square_center(self, file_index, rank_index):
        if not 0 <= file_index < self.files or not 0 <= rank_index < self.ranks:
            raise ValueError("Los índices de casilla deben estar entre 0 y 7")
        return (
            self.origin_x + (file_index + 0.5) * self.square_size,
            self.origin_y + (rank_index + 0.5) * self.square_size,
        )

    def squares(self):
        """Itera (nombre, columna, fila, centro_x, centro_y)."""
        for rank in range(self.ranks):
            for file_index in range(self.files):
                x, y = self.square_center(file_index, rank)
                yield square_name(file_index, rank), file_index, rank, x, y
