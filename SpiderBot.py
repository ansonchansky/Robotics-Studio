from math import sin, cos
from pylx16a.lx16a import *
import time

LX16A.initialize("/dev/ttyUSB0", 0.1)

try:
    servo11 = LX16A(11)
    servo12 = LX16A(12)
    servo21 = LX16A(21)
    servo22 = LX16A(22)
    servo31 = LX16A(31)
    servo32 = LX16A(32)
    servo41 = LX16A(41)
    servo42 = LX16A(42)
    servo11.set_angle_limits(0, 240)
    servo12.set_angle_limits(0, 240)
    servo21.set_angle_limits(0, 240)
    servo22.set_angle_limits(0, 240)
    servo31.set_angle_limits(0, 240)
    servo32.set_angle_limits(0, 240)
    servo41.set_angle_limits(0, 240)
    servo42.set_angle_limits(0, 240)
except ServoTimeoutError as e:
    print(f"Servo {e.id_} is not responding. Exiting...")
    quit()

t = 0
while True:
    servo11.move(sin(t) * 30 + 120)
    servo12.move(cos(t) * 30 + 120)
    servo21.move(sin(t+0.25) * 30 + 120)
    servo22.move(cos(t+0.25) * 30 + 120)
    servo31.move(sin(t+0.4) * 30 + 120)
    servo32.move(cos(t+0.5) * 30 + 120)
    servo41.move(sin(t+0.65) * 30 + 120)
    servo42.move(cos(t+0.75) * 30 + 120)

    time.sleep(0.05)
    t += 0.1
