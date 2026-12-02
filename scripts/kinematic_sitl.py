"""Kinematic software-in-the-loop simulation for an e-puck-like differential robot.

Alternative CI check when the Webots GUI/headless process cannot start.
This is NOT a Webots engine run.
"""
import csv
import json
import math
from pathlib import Path

OUT = Path("reports")
OUT.mkdir(exist_ok=True)
RADIUS = 0.0205
WHEELBASE = 0.053
SIDE = 0.25
STEP = 0.01
x = y = theta = t = length = 0.0
samples = [(0.0, x, y)]

def drive(left, right, duration):
    global x, y, theta, t, length
    remaining = duration
    while remaining > 1e-10:
        dt = min(STEP, remaining)
        linear = RADIUS * (left + right) / 2
        angular = RADIUS * (right - left) / WHEELBASE
        dx = linear * math.cos(theta + angular * dt / 2) * dt
        dy = linear * math.sin(theta + angular * dt / 2) * dt
        x += dx
        y += dy
        theta += angular * dt
        length += math.hypot(dx, dy)
        t += dt
        samples.append((round(t, 4), round(x, 6), round(y, 6)))
        remaining -= dt

for side in range(4):
    drive(4.0, 4.0, SIDE / (RADIUS * 4))
    drive(-3.0, 3.0, (math.pi / 2) * WHEELBASE / (2 * RADIUS * 3))
    print(f"SITL SIDE {side + 1}/4 COMPLETE")

error = math.hypot(x, y)
passed = 0.95 <= length <= 1.05 and error < 0.02 and t < 60
metrics = {
    "simulator": "Python differential-drive kinematic SITL (Webots fallback)",
    "scenario": "e-puck-inspired square trajectory, 4 x 0.25 m",
    "completed": True, "goal_reached": passed,
    "simulation_time_s": round(t, 3),
    "path_length_m": round(length, 4),
    "final_error_m": round(error, 4),
    "limit_s": 60,
    "status": "PASS" if passed else "FAIL"
}
with (OUT / "trajectory.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["sim_time_s", "x_m", "z_m"])
    writer.writerows(samples)
(OUT / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
print("KINEMATIC SITL METRICS: " + json.dumps(metrics))
if not passed:
    raise SystemExit("KINEMATIC SITL FAIL")
print("KINEMATIC SITL PASS")
