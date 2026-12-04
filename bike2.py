# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 10:27:24 2026

@author: talal
"""

from matplotlib import pyplot as plt
import numpy as np

v0 = 4
m = 70
p = 400
dt = 0.1
time = np.arange(0,200+dt,dt)
Cd = 0.9
A = 0.33
pp = 1.225
n = 2E-5
h = 2*m
theta = np.arctan(0.1)
g = 9.8

def myODE(P, m, v):
    return (P/(m*v)) - ((0.5*Cd*pp*A*(v**2))/m) - ((n * A * v)/h) - (g*np.sin(theta))
def euler(P, m, v, dt):
    return v + myODE(P,m,v)*dt

solution  = [v0]

for i in range(1, len(time)):
    solution.append(euler(p, m, solution[-1], dt))
    
plt.plot(time, solution, label = "y")
plt.legend()
plt.xlabel("Time")
plt.ylabel("Velocity")
plt.title("Velocity vs Time Bicycle")
plt.show()