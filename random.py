# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:40:54 2026

@author: talal
"""

import numpy as np
from matplotlib import pyplot as plt
import random


n = 100
#I had the modify the solver a little because I couldn't
#figure out a way to keep it the same and solve for part 3

#walk is a 2d list with walker first and position second
walk = []
steps = [0]
walkers = 500
#walkercount = []
for i in range(0, walkers):
    row = [0]
    walk.append(row)

for ii in range(0, walkers):
    for step in range(n-1):
        walk[ii].append(walk[ii][-1]+(random.randint(-1,1)))

for step in range(n-1):        
    steps.append(step+1)

#print(steps)    
#print(walk)
#print(walk[-1][-1])

#mean calc
meanlist = []
for iiii in range(walkers):
    mean = (walk[iiii][-1])
    meanlist.append(mean)
truemean = np.mean(meanlist)
print(truemean)

#squared mean calc
meanlist2 = []
meanlist3 = []
#for i2 in range(0, walkers):
#    row = [0]
#    meanlist3.append(row)
for iiii in range(walkers):
    mean2 = (walk[iiii][-1])**2
    meanlist2.append(mean2)
truemean2 = np.mean(meanlist2)
print(truemean2)

meansquared = np.array(walk)
for i5 in range(walkers):
    meanlist3.append(np.mean(meansquared[:, 0:i5:1]**2))

plt.figure(1)
for iii in range(walkers):
    plt.plot(steps, walk[iii])
plt.xlabel('Step Number')
plt.ylabel('Position')
plt.title(str(int(walkers)) + ' Walkers')

plt.figure(2)
np.array(meanlist3)
plt.plot(steps, meanlist3[:100])
plt.xlabel('Step Number')
plt.ylabel('Mean Displacement Squared')
plt.title('Mean Displacement Squared vs Step Number')


plt.show()
    