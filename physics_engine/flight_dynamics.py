from config.aircraft_params import AIRCRAFT
from config.environment_params import GRAVITY, AIR_DENSITY
from physics_engine.aerodynamics import lift, drag

def update_state(state, throttle, elevator, dt=0.1):
    velocity = state["velocity"]
    altitude = state["altitude"]

    L = lift(AIR_DENSITY, velocity, AIRCRAFT["wing_area"])
    D = drag(AIR_DENSITY, velocity, AIRCRAFT["wing_area"])

    acceleration = (throttle * AIRCRAFT["max_thrust"] - D)/AIRCRAFT["mass"] - GRAVITY
    velocity += acceleration * dt
    altitude += velocity * dt
    return {"velocity": velocity, "altitude": altitude}