
import pygame

from Config.robot_config import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    ARM_SCALE
)


class Renderer:

    def __init__(self, screen):

        self.screen = screen

        self.background = (30, 30, 35)
        self.arm_color = (80, 180, 230)
        self.joint_color = (240, 190, 80)
        self.gripper_color = (100, 220, 130)

        self.scale = ARM_SCALE

        self.origin_x = WINDOW_WIDTH // 2
        self.origin_y = WINDOW_HEIGHT // 2 + 100

        self.font = pygame.font.SysFont("Arial", 18, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 15)

    def draw_arm(self, arm):

        elbow_x, elbow_y, hand_x, hand_y = arm.calculate_position()

        base = (self.origin_x, self.origin_y)

        elbow = (
            int(self.origin_x + elbow_x * self.scale),
            int(self.origin_y - elbow_y * self.scale)
        )

        hand = (
            int(self.origin_x + hand_x * self.scale),
            int(self.origin_y - hand_y * self.scale)
        )

        self.screen.fill(self.background)

        # Dibujar segmentos
        pygame.draw.line(
            self.screen, self.arm_color, base, elbow, 12
        )

        pygame.draw.line(
            self.screen, self.arm_color, elbow, hand, 12
        )

        # Articulaciones
        pygame.draw.circle(self.screen, self.joint_color, base, 15)
        pygame.draw.circle(self.screen, self.joint_color, elbow, 12)

        # Garra
        pygame.draw.circle(self.screen, self.gripper_color, hand, 10)

        # Etiquetas
        labels = [
            ("BASE", base[0] + 18, base[1] + 10),
            ("CODO", elbow[0] + 15, elbow[1] - 25),
            ("GARRA", hand[0] + 15, hand[1] - 25)
        ]

        for text, x, y in labels:
            label = self.font.render(text, True, (255, 255, 255))
            self.screen.blit(label, (x, y))

        # Panel de información
        info = [
            f"Hombro: {arm.angle1} grados",
            f"Codo: {arm.angle2} grados",
            f"Orientación final: {arm.angle1 + arm.angle2} grados"
        ]

        for index, text in enumerate(info):
            surface = self.small_font.render(
                text, True, (220, 220, 220)
            )

            self.screen.blit(surface, (20, 20 + index * 25))
