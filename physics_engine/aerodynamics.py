def lift(air_densit, velocity, wing_area, cl=1.2):
    return 0.5 * air_density * velocity**2 * wing_area * cl

def drag(air_density, velocity, wing_area, cd=0.03):
    return 0.5 * air_density * velocity**2 * wing_area * cd