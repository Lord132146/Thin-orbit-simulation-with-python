import math
import numpy as np

G = 1000.0
M = 1000.0

X = 10.0
Z = 10.0

F0 = 100.00
E0 = 100.0
Pi = math.pi

class Force:
    def __init__(self):
        self.center = [400,300]
        self.X = 1.0
        self.Z = 1.0

    #x is angle
    
    def V(self,x):
        a = 1/math.sqrt(1+self.X**2+self.Z**2-2*self.X*math.cos(x))

        return (E0 / (2*Pi))* a


    def F_x(self,x):
        if self.Z == 0:
            return 0
        
        a = (math.cos(x)-self.X)/(math.sqrt(1+self.X**2+self.Z**2-2*self.X*math.cos(x)))**3
        return (F0 / (2*Pi))* a

    def F_z(self,x):
        if self.Z == 0:
            return 0
        a = self.Z/(math.sqrt(1+self.X**2+self.Z**2-2*self.X*math.cos(x)))**3
        return (-F0 / (2*Pi))* a

    def integral_solver(self,f):
        a = 0
        b = 2 * math.pi

        n = 1000

        h = (b-a)/n
        total = h/2
        sum =  f(a) + f(b)
        for i in range(1,n):
            sum += 2*f(a +h*i)

        total *= sum
        return total


    def force(self,f):
        return self.integral_solver(f)

    def get_pos(self , pos):
        self.X = pos[0]
        self.Z = pos[1]

