import random

def read_altimeter(altitude):
    return altitude + random.gauss(0, 0.5)

def read_airspeed(velocity):
    return velocity + random.gauss(0, 0.3)