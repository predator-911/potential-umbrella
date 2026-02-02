
import math
def calculate_emi(P, rate, n):
    r = rate / (12*100)
    return round((P*r*(1+r)**n)/((1+r)**n-1), 2)
