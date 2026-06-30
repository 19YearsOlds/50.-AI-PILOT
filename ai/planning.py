def simple_plan(current_alt, target_alt):
    error = target_alt - current_alt
    throttle = 0.5 + 0.01 * error
    elevator = 0.1 * error
    return clamp(throttle, 0, 1), clamp(elevator, -1, 1)