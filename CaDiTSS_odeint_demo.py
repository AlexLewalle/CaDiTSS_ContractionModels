#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo for basic odeint implementation
"""

import numpy as np
from matplotlib import pyplot as plt
from scipy.integrate import odeint


#%% Model parameters

sigma = 10.0
beta = 8.0/3.0


#%% ODE system

def dYdt(Y, t, args):
    x, y, z = Y
    rho = args             # additional 'condition' parameter defined at run-time

    dxdt = sigma * (y-x)
    dydt = x * (rho - z) - y
    dzdt = x * y - beta * z

    return [dxdt, dydt, dzdt]    


#%% Solve ODE system

# Define initial conditions
Y0 = [1.1, 1.0, 1.0]

tmax = 50
npts = 10000
t = np.linspace(0, tmax, npts)

rho_test = 50.0 
Ysol = odeint(dYdt, Y0, t, args=(rho_test,))


#%% Display results

fig1, ax1 = plt.subplots(nrows=3)
for j in range(3):
    ax1[j].plot(t, Ysol[:, j])
    ax1[j].set_ylabel(['x', 'y', 'z'][j])
fig1.tight_layout()

fig2, ax2 = plt.subplots()
ax2.plot(Ysol[:,0], Ysol[:,1])
ax2.set_xlabel('x')
ax2.set_ylabel('y')




