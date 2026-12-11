def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    total = 0 
    for s in speeds: 
        total += 100/s 
    distance = len(speeds)*100
    return distance/total
