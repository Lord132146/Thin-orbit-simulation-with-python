import math
import numpy as np

G = 1
M = 1

#change these for initiall postion
X = 0.0
Z = 0.5

F0 = 1
E0 = 1
Pi = math.pi

class Force:
    def __init__(self):
        self.center = [400,300]
        self.X = X
        self.Z = Z

    #x is angle
    
    def V(self,x):
        a = -1/math.sqrt(1+self.X**2+self.Z**2-2*self.X*math.cos(x))

        return (E0 / (2*Pi))* a


    def F_x(self,x):
        #if self.Z == 0:
            #return 0
        
        a = (math.cos(x)-self.X)/(math.sqrt(1+self.X**2+self.Z**2-2*self.X*math.cos(x)))**3
        return (F0 / (2*Pi))* a

    def F_z(self,x):
        #if self.Z == 0:
         #   return 0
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

    def potential(self,f):
        return self.integral_solver(f)
    
    def get_pos(self , pos):
        self.X = pos[0]
        self.Z = pos[1]

    def give_pos(self):
        return [X,Z]

