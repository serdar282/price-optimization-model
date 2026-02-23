"""
Price Optimization Model
Demand: Q = 500 - 2P
Cost: C = 40
Calculates revenue-maximizing and profit-maximizing prices.
"""

import numpy as np
import matplotlib.pyplot as plt

P = np.linspace(0, 300, 300)


Q = 500 - 2*P


Q = np.maximum(Q, 0)


Revenue = P * Q


dRevenue = 500 - 4*P

P_rev_opt = 500 / 4


C = 40  # sanal maliyet

Profit = (P - C) * Q

dProfit = -4*P + 580

P_profit_opt = 580 / 4


print("Revenue Maximizing Price:", P_rev_opt)
print("Profit Maximizing Price:", P_profit_opt)


plt.figure(figsize=(8,5))
plt.plot(P, Q)
plt.title("Demand Function")
plt.xlabel("Price")
plt.ylabel("Quantity")
plt.show()


plt.figure(figsize=(8,5))
plt.plot(P, Revenue)
plt.axvline(P_rev_opt, color="red", linestyle="--")
plt.title("Revenue Function")
plt.xlabel("Price")
plt.ylabel("Revenue")
plt.show()


plt.figure(figsize=(8,5))
plt.plot(P, Profit)
plt.axvline(P_profit_opt, color="green", linestyle="--")
plt.title("Profit Function")
plt.xlabel("Price")
plt.ylabel("Profit")
plt.show()


plt.figure(figsize=(8,5))
plt.plot(P, dProfit)
plt.axhline(0, linestyle="--")
plt.axvline(P_profit_opt, color="green", linestyle="--")
plt.title("Derivative of Profit")
plt.xlabel("Price")
plt.ylabel("dProfit/dP")
plt.show()