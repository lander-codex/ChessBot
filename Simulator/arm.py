
import math

from Simulator.geometry import inverse_kinematics

from Config.robot_config import (
    INITIAL_ANGLE_1,
    INITIAL_ANGLE_2,
    MIN_ANGLE_1,
    MAX_ANGLE_1,
    MIN_ANGLE_2,
    MAX_ANGLE_2,
    ANGLE_STEP
)


class Arm:

    def __init__(self, length1, length2):

        self.length1 = length1
        self.length2 = length2

        self.angle1 = INITIAL_ANGLE_1
        self.angle2 = INITIAL_ANGLE_2

        self.base_x = 0
        self.base_y = 0

    def move_joint(self, joint, direction):

        if joint == 1:
            self.angle1 += ANGLE_STEP * direction

            self.angle1 = max(
                MIN_ANGLE_1,
                min(MAX_ANGLE_1, self.angle1)
            )

        elif joint == 2:
            self.angle2 += ANGLE_STEP * direction

            self.angle2 = max(
                MIN_ANGLE_2,
                min(MAX_ANGLE_2, self.angle2)
            )

    def move_to(self, x, y, elbow_up=True):

        result = inverse_kinematics(
            x,
            y,
            self.length1,
            self.length2,
            elbow_up
        )

        if result is None:
            return False

        angle1, angle2 = result

        # Comprobar límites articulares
        if not (
            MIN_ANGLE_1 <= angle1 <= MAX_ANGLE_1
            and MIN_ANGLE_2 <= angle2 <= MAX_ANGLE_2
        ):
            return False

        self.angle1 = angle1
        self.angle2 = angle2

        return True

    def can_reach(self, x, y, elbow_up=True, safety_margin=0):
        """Comprueba IK y límites sin modificar el estado actual del brazo.

        ``safety_margin`` reserva margen en los extremos del alcance para
        que una casilla no se marque como válida por unos pocos milímetros.
        """
        distance = math.hypot(x, y)
        if not (
            abs(self.length1 - self.length2) + safety_margin <= distance
            <= self.length1 + self.length2 - safety_margin
        ):
            return False

        result = inverse_kinematics(x, y, self.length1, self.length2, elbow_up)
        if result is None:
            return False
        angle1, angle2 = result
        return (
            MIN_ANGLE_1 <= angle1 <= MAX_ANGLE_1
            and MIN_ANGLE_2 <= angle2 <= MAX_ANGLE_2
        )

    def reset(self):

        self.angle1 = INITIAL_ANGLE_1
        self.angle2 = INITIAL_ANGLE_2

    def calculate_position(self):

        a1 = math.radians(self.angle1)
        a2 = math.radians(self.angle1 + self.angle2)

        elbow_x = self.length1 * math.cos(a1)
        elbow_y = self.length1 * math.sin(a1)

        hand_x = elbow_x + self.length2 * math.cos(a2)
        hand_y = elbow_y + self.length2 * math.sin(a2)

        return elbow_x, elbow_y, hand_x, hand_y
