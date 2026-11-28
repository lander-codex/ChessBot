
import pygame

from Simulator.renderer import Renderer
from Simulator.arm import Arm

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

renderer = Renderer(screen)

running = True

# Estado del objetivo
target = None
target_reachable = False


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

        # Seleccionar objetivo con el ratón
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                mouse_x, mouse_y = event.pos

                # Convertir coordenadas de pantalla
                # a coordenadas matemáticas del brazo

                target_x = (
                    mouse_x - renderer.origin_x
                ) / renderer.scale

                target_y = (
                    renderer.origin_y - mouse_y
                ) / renderer.scale

                target = (target_x, target_y)

                target_reachable = arm.move_to(
                    target_x,
                    target_y
                )

    renderer.draw_arm(arm)

    # Dibujar objetivo
    if target is not None:

        screen_x = int(
            renderer.origin_x + target[0] * renderer.scale
        )

        screen_y = int(
            renderer.origin_y - target[1] * renderer.scale
        )

        color = (
            (100, 220, 130)
            if target_reachable
            else (240, 80, 80)
        )

        pygame.draw.circle(
            screen,
            color,
            (screen_x, screen_y),
            9
        )

        pygame.draw.circle(
            screen,
            (255, 255, 255),
            (screen_x, screen_y),
            13,
            2
        )

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
