import numpy as np
a=0.3658
b=4.267e-5
T=300
P=50e5
R=8.314
E=1
F=-((b+(R*T)/P))
G=(a/P)
H=-((a*b)/P)
coef=[E,F,G,H]
solutions=np.roots(coef)
print(solutions)


