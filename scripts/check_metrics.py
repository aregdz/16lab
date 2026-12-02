"""Fail CI when the simulator did not reach its quality targets."""
import json
from pathlib import Path
p = Path("reports/metrics.json")
assert p.exists(), "Webots did not produce metrics.json"
m = json.loads(p.read_text(encoding="utf-8"))
assert m["completed"], "Controller did not complete the square"
assert m["goal_reached"], "Square trajectory validation failed"
assert 0.60 <= m["path_length_m"] <= 2.0, "Invalid path length"
assert m["final_error_m"] <= 0.22, "Robot did not return close to start"
assert m["simulation_time_s"] < 60, "Simulation exceeded the time limit"
assert Path("reports/trajectory.csv").exists(), "Trajectory CSV is missing"
print("SITL QUALITY GATE PASS")
print(f"time={m['simulation_time_s']}s; path={m['path_length_m']}m; final_error={m['final_error_m']}m")
