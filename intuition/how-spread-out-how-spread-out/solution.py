def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = sum(values)/len(values)
    total = 0 
    for v in values: 
        total += (v-mean)**2
    return (total/len(values))**0.5

