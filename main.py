
import pygame

from Simulator.renderer import Renderer
from Simulator.arm import Arm
from Board.board import ChessBoard
from Board.coordinates import square_name

from Config.robot_config import (
    ARM_LENGTH_1,
    ARM_LENGTH_2,
    WINDOW_WIDTH,
    WINDOW_HEIGHT
)


pygame.init()

screen = pygame.display.set_mode(
    (WINDOW_WIDTH, WINDOW_HEIGHT)
)

pygame.display.set_caption("ChessBot Simulator V0.3")

clock = pygame.time.Clock()

arm = Arm(ARM_LENGTH_1, ARM_LENGTH_2)
board = ChessBoard()

renderer = Renderer(screen)

running = True

# Estado del objetivo
target = None
target_reachable = False
selected_square = None


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Controles del teclado
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                arm.move_joint(1, -1)

            elif event.key == pygame.K_RIGHT:
                arm.move_joint(1, 1)

            elif event.key == pygame.K_UP:
                arm.move_joint(2, 1)

            elif event.key == pygame.K_DOWN:
                arm.move_joint(2, -1)

            elif event.key == pygame.K_r:
                arm.reset()
                target = None
                target_reachable = False
                selected_square = None

        # Seleccionar objetivo con el ratón
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_x, mouse_y = event.pos

                if renderer.side_rect.collidepoint(event.pos):
                    target_x, target_y = renderer.side_screen_to_world(event.pos)
                    selected_square = None
                elif renderer.top_rect.collidepoint(event.pos):
                    target_x, target_y = renderer.top_screen_to_world(event.pos)
                    file_index = int((target_x - board.origin_x) // board.square_size)
                    rank_index = int((target_y - board.origin_y) // board.square_size)
                    selected_square = (
                        square_name(file_index, rank_index)
                        if 0 <= file_index < 8 and 0 <= rank_index < 8
                        else None
                    )
                else:
                    continue

                target = (target_x, target_y)

                target_reachable = arm.move_to(
                    target_x,
                    target_y
                )

    renderer.draw_scene(
        arm, board, target, target_reachable, selected_square
    )

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
