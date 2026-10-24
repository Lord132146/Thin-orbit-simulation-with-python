import math
import numpy as np

G = 1.0
M = 1.0

X = 1.0
Z = 1.0

F0 = 1.0
E0 = 1.0
Pi = math.pi

class Force:
    def __init__(self):
        self.center = [400,300]

    #x is angle
    
    def V(x):
        a = 1/math.sqrt(1+X**2+Z**2-2*X*math.cos(x))

        return (E0 / (2*Pi))* a


    def F_x(x):
        a = (math.cos(x)-X)/(math.sqrt(1+X**2+Z**2-2*X*math.cos(x)))**3
        return (F0 / (2*Pi))* a

    def F_z(x):
        a = Z/(math.sqrt(1+X**2+Z**2-2*X*math.cos(x)))**3
        return (-F0 / (2*Pi))* a

    def integral_solver(f):
        a = 0
        b = 2 * math.pi

        n = 1000

        h = (a-b)/n
        total = h/2
        sum = 0
        for i in range(0,n):
            sum += f(a +h*i)

        total *= sum
        return total


    def force(f):
        return f

