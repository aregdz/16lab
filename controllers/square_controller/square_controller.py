"""Autonomous square motion in a Webots e-puck (no direct position editing)."""
import json
import math
from pathlib import Path
from controller import Robot

TIME_STEP = 32
WHEEL_RADIUS = 0.0205
AXLE_LENGTH = 0.053
SIDE_METERS = 0.25
FORWARD_SPEED = 4.0
TURN_SPEED = 3.0
REPORTS = Path("/workspace/reports")

robot = Robot()
left = robot.getDevice("left wheel motor")
right = robot.getDevice("right wheel motor")
left.setPosition(float("inf"))
right.setPosition(float("inf"))

def move(left_speed, right_speed, duration):
    left.setVelocity(left_speed)
    right.setVelocity(right_speed)
    steps = math.ceil(duration * 1000 / TIME_STEP)
    for _ in range(steps):
        if robot.step(TIME_STEP) == -1:
            raise RuntimeError("Simulation stopped before movement ended")

print("SITL START: e-puck moving in a square", flush=True)
for corner in range(4):
    move(FORWARD_SPEED, FORWARD_SPEED, SIDE_METERS / (WHEEL_RADIUS * FORWARD_SPEED))
    move(-TURN_SPEED, TURN_SPEED, (math.pi / 2) * AXLE_LENGTH / (2 * WHEEL_RADIUS * TURN_SPEED))
    print(f"SQUARE SIDE {corner + 1}/4 COMPLETE", flush=True)

left.setVelocity(0.0)
right.setVelocity(0.0)
REPORTS.mkdir(exist_ok=True, parents=True)
(REPORTS / "controller-status.json").write_text(
    json.dumps({"completed": True, "sides": 4, "side_length_m": SIDE_METERS}, indent=2),
    encoding="utf-8",
)
print("SQUARE CONTROLLER COMPLETE: 4 sides", flush=True)
for _ in range(4):
    robot.step(TIME_STEP)
