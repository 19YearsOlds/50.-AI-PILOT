from physics_engine.flight_dynamics import update_state
from physics_engine.sensors import read_altimeter, read_airspeed
from ai.decision_maker import PilotAI
from ai.planning import simple_plan
from explainability.pilot_rationale import explain

state = {"altitude": 1000, "velocity": 200}
target_altitude = 1500

for t in range(20):
    throttle, elevator = simple_plan(state["altitude"], target_altitude)
    state = update_state(state, throttle, elevator)

    alt_sensor = read_altimeter(state["altitude"])
    vel_sensor = read_airspeed(state["velocity"])

    print(explain(state, (throttle, elevator)))