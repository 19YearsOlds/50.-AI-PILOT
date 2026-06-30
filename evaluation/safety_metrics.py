def safe(altitude, velocity, max_g):
    return altitude > 0 and velocity > 0 and max_g <= 5