def reward(state, target_altitude):
    altitude_error = abs(state["altitude"] - target_altitude)
    return max(0, 1 - altitude_error / 1000)