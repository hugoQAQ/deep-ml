def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    n = len(factors)
    product = 1
    for f in factors:
        product *= f 
    return product**(1/n)

