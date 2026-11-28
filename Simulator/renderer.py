import pygame

from Config.robot_config import ARM_SCALE, REACH_SAFETY_MARGIN


class Renderer:
    """Renderiza la vista lateral de la IK y la proyección cenital XY."""

    def __init__(self, screen):
        self.screen = screen
        width, height = screen.get_size()
        self.side_rect = pygame.Rect(0, 0, width // 2, height)
        self.top_rect = pygame.Rect(width // 2, 0, width - width // 2, height)
        self.background = (30, 30, 35)
        self.arm_color = (80, 180, 230)
        self.joint_color = (240, 190, 80)
        self.gripper_color = (100, 220, 130)
        self.scale = ARM_SCALE
        self.origin_x = self.side_rect.centerx
        self.origin_y = self.side_rect.centery + 100
        self.top_scale = min(self.top_rect.width, self.top_rect.height) / 850
        self.top_origin = self.top_rect.center
        self.font = pygame.font.SysFont("Arial", 18, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 15)

    def side_screen_to_world(self, point):
        return ((point[0] - self.origin_x) / self.scale,
                (self.origin_y - point[1]) / self.scale)

    def top_world_to_screen(self, x, y):
        return (int(self.top_origin[0] + x * self.top_scale),
                int(self.top_origin[1] - y * self.top_scale))

    def top_screen_to_world(self, point):
        return ((point[0] - self.top_origin[0]) / self.top_scale,
                (self.top_origin[1] - point[1]) / self.top_scale)

    def draw_arm(self, arm):
        elbow_x, elbow_y, hand_x, hand_y = arm.calculate_position()
        base = (self.origin_x, self.origin_y)
        elbow = (int(self.origin_x + elbow_x * self.scale), int(self.origin_y - elbow_y * self.scale))
        hand = (int(self.origin_x + hand_x * self.scale), int(self.origin_y - hand_y * self.scale))
        pygame.draw.line(self.screen, self.arm_color, base, elbow, 12)
        pygame.draw.line(self.screen, self.arm_color, elbow, hand, 12)
        pygame.draw.circle(self.screen, self.joint_color, base, 15)
        pygame.draw.circle(self.screen, self.joint_color, elbow, 12)
        pygame.draw.circle(self.screen, self.gripper_color, hand, 10)
        self._text("VISTA LATERAL / IK", self.side_rect.x + 15, 12, self.font)
        for label, point in (("BASE", base), ("CODO", elbow), ("GARRA", hand)):
            self._text(label, point[0] + 15, point[1] - 23, self.small_font)
        for index, value in enumerate((f"Hombro: {arm.angle1:.1f}°", f"Codo: {arm.angle2:.1f}°", f"Final: {arm.angle1 + arm.angle2:.1f}°")):
            self._text(value, self.side_rect.x + 15, 42 + index * 22, self.small_font)

    def draw_top_down(self, board, arm, selected_square=None):
        self._text("VISTA CENITAL / TABLERO", self.top_rect.x + 15, 12, self.font)
        base = self.top_world_to_screen(0, 0)
        radius = int((arm.length1 + arm.length2 - REACH_SAFETY_MARGIN) * self.top_scale)
        pygame.draw.circle(self.screen, (65, 85, 105), base, radius, 1)
        pygame.draw.line(self.screen, (75, 75, 80), (self.top_rect.left, base[1]), (self.top_rect.right, base[1]), 1)
        pygame.draw.line(self.screen, (75, 75, 80), (base[0], self.top_rect.top), (base[0], self.top_rect.bottom), 1)
        pygame.draw.circle(self.screen, self.joint_color, base, 8)
        self._text("BASE (0, 0)", base[0] + 10, base[1] + 8, self.small_font)
        for name, file_index, rank_index, x, y in board.squares():
            left, top = self.top_world_to_screen(board.origin_x + file_index * board.square_size, board.origin_y + (rank_index + 1) * board.square_size)
            side = max(1, round(board.square_size * self.top_scale))
            reachable = arm.can_reach(x, y, safety_margin=REACH_SAFETY_MARGIN)
            rect = pygame.Rect(left, top, side, side)
            pygame.draw.rect(self.screen, (48, 132, 76) if reachable else (160, 55, 55), rect)
            pygame.draw.rect(self.screen, (220, 220, 220), rect, 1)
            if name == selected_square:
                pygame.draw.rect(self.screen, (255, 220, 80), rect, 3)
            label = self.small_font.render(name, True, (245, 245, 245))
            self.screen.blit(label, label.get_rect(center=rect.center))
        self._text("Verde: IK + límites + margen | Rojo: fuera de alcance", self.top_rect.x + 15, self.top_rect.bottom - 26, self.small_font)

    def draw_scene(self, arm, board, target=None, target_reachable=False, selected_square=None):
        self.screen.fill(self.background)
        pygame.draw.line(self.screen, (120, 120, 125), (self.top_rect.left, 0), (self.top_rect.left, self.top_rect.bottom), 2)
        self.draw_arm(arm)
        self.draw_top_down(board, arm, selected_square)
        if target is not None:
            point = (int(self.origin_x + target[0] * self.scale), int(self.origin_y - target[1] * self.scale))
            pygame.draw.circle(self.screen, (100, 220, 130) if target_reachable else (240, 80, 80), point, 9)
            pygame.draw.circle(self.screen, (255, 255, 255), point, 13, 2)

    def _text(self, value, x, y, font):
        self.screen.blit(font.render(value, True, (220, 220, 220)), (x, y))
