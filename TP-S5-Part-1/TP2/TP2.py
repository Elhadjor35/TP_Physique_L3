#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Sep 23 15:13:06 2026

@author: elhadj
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

U = np.array(
    [-143.3, -152.2, -153.1, -152.2, 156.9, 156.6, 156.9, 157.5]
)
I = np.array([-40,-20, -10, -5,5, 10, 20, 40])


#X = np.exp(-c_2 / (lbd * T))

#Y = np.exp(-c_2 / (lbd * T_0))

plt.plot(I, U, "+")

plt.show()
