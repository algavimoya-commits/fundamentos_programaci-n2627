import numpy as np

temperaturas = np.linspace(0,1000,5)
celsius = temperaturas.tolist()
farenheit = []
for temperaturas in celsius:
    farenheit.append(temperaturas*9/5+32)

print("celsius:",celsius)
print("farenheit:",farenheit)