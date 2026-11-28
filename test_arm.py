
from Simulator.arm import Arm

arm = Arm(180, 180)

success = arm.move_to(200, 150)

print("Movimiento realizado:", success)
print("Hombro:", arm.angle1)
print("Codo:", arm.angle2)

print("Posición final:", arm.calculate_position())
