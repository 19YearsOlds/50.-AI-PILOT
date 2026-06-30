def explain(state, action):
    return f"Throttle={action[0]:.2f}, Elevator={action[1]:.2f}, Altitude={state['altitude']:.2f}, Velocity={state['velocity']:.2f}"