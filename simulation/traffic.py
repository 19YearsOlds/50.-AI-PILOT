def collision_risk(pos1, pos2):
    distance = abs(pos1 - pos2)
    return 1.0 if distance < 50 else 0.0