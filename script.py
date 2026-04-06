# make a converter to get the values and evaluate the remaining values 
import math
def getAllValues():
    dd = input("Input percent of homozegous dominent: ")  
    dr = input("Input percent of heterozegous: ")
    rr = input("Input percent of homozegous recessive: ")
    r = input("Input the ratio for recessive alleles in the population: ")
    d = input("Input the ratio for dominent alleles in the population: ")
    return dd , dr , rr , r , d
#'' is a empty value 

def allelesAvalibility(d , r):
    # d + r = 1 (in percents!)
    if d == '':
        d = abs(float(r) - 1)
    elif r == '':
        r = abs(float(d) - 1)
    return d , r 

def evaluateRemainingValues(d , r): 
    dd = d * d 
    dr = d * r * 2
    rr = r * r 
    return dd , dr , rr  

def evaluateValues():
    dd , dr , rr , r , d = getAllValues()
    if dd == '' and dr == '' and rr == '' and r == '' and d == '':
        print("No values Disclosed")
    elif r != '':
        d , r = allelesAvalibility(d , r)
        dd, dr, rr, = evaluateRemainingValues(float(d) , float(r))
    elif d != '':
        d , r = allelesAvalibility(d , r)
        dd, dr, rr, = evaluateRemainingValues(float(d) , float(r))
    elif dd != '':
        d = math.sqrt(float(dd))
        d , r = allelesAvalibility(d , r)
        dd, dr, rr, = evaluateRemainingValues(float(d) , float(r))
    elif rr != '':
        r = math.sqrt(float(rr))
        d , r = allelesAvalibility(d , r)
        dd, dr, rr, = evaluateRemainingValues(float(d) , float(r))
    # elif dr != '': 
    #     print("Not enough values to evaluate")
    else:
        print("All Values incorrect")
    print(f"R: {r}")
    print(f"D: {d}")
    print(f"RR: {rr}")
    print(f"DR: {dr}")
    print(f"DD: {dd}")
evaluateValues()