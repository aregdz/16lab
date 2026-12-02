"""Measure robot movement in simulated world and terminate Webots."""
import csv
import json
import math
from pathlib import Path
from controller import Supervisor

OUT = Path("/workspace/reports")
OUT.mkdir(parents=True, exist_ok=True)
robot = Supervisor()
node = robot.getFromDef("EPUCK")
assert node is not None, "Robot DEF EPUCK not found"
initial = node.getPosition()
previous = initial
trail = []
length = 0.0
dt = int(robot.getBasicTimeStep())
deadline_s = 55.0
result_file = OUT / "controller-status.json"
if result_file.exists():
    result_file.unlink()

while robot.step(dt) != -1:
    p = node.getPosition()
    length += math.dist((p[0], p[2]), (previous[0], previous[2]))
    previous = p
    elapsed = robot.getTime()
    trail.append((round(elapsed, 3), round(p[0], 5), round(p[2], 5)))
    if result_file.exists() or elapsed > deadline_s:
        break

last = node.getPosition()
final_error = math.dist((initial[0], initial[2]), (last[0], last[2]))
completed = result_file.exists() and json.loads(result_file.read_text())["completed"]
passes = completed and 0.60 <= length <= 2.00 and final_error <= 0.22 and robot.getTime() < 60
with (OUT / "trajectory.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["sim_time_s", "x_m", "z_m"])
    writer.writerows(trail)
summary = {
    "simulator": "Webots R2025a",
    "scenario": "e-puck square trajectory, 4 x 0.25 m",
    "completed": bool(completed),
    "goal_reached": bool(passes),
    "simulation_time_s": round(robot.getTime(), 3),
    "path_length_m": round(length, 4),
    "final_error_m": round(final_error, 4),
    "limit_s": 60,
    "status": "PASS" if passes else "FAIL",
}
(OUT / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
print("SITL METRICS: " + json.dumps(summary), flush=True)
print("SITL " + ("PASS" if passes else "FAIL"), flush=True)
robot.simulationQuit(0 if passes else 1)
