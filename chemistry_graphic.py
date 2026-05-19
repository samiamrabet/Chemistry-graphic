# Erreurs-types sur slope et intercept
import numpy as np
import matplotlib.pyplot as plt
concentrations = np.array([0.0, 1.0e-6, 2.0e-6, 3.0e-6, 5.0e-6, 6.0e-6, 8.0e-6])
absorbances = np.array([0.0, 0.104, 0.314, 0.527, 0.631, 0.850, 1.02])

slope, intercept = np.polyfit(concentrations, absorbances, 1)


line = slope*concentrations + intercept
n = len(concentrations)

mean_x = np.mean(concentrations)
mean_y = sum(absorbances)/n
numerator = sum((concentrations[i]-mean_x)*(absorbances[i]-mean_y) for i in range(n))
denominator = (sum((concentrations[i]-mean_x)**2 for i in range(n)) * sum((absorbances[i]-mean_y)**2 for i in range(n)))**0.5
r = numerator / denominator

s_err = np.sqrt(np.sum((absorbances - line)**2) / (n-2))

slope_uncertainty = s_err / np.sqrt(np.sum((concentrations - mean_x)**2))
intercept_uncertainty = s_err * np.sqrt(1/n + mean_x**2 / np.sum((concentrations - mean_x)**2))

print(f"Incertitude sur la pente = {slope:.2e} ± {slope_uncertainty:.2e}")
print(f"Incertitude sur l'ordonnée à l'origine = {intercept:.2f} ± {intercept_uncertainty:.2f}")

#Graphique
plt.scatter(concentrations, absorbances, color='blue', label='Points expérimentaux')
plt.plot(concentrations, line, color='red', label=f'Droite ajustée : A = {slope:.2e}·C + {intercept:.2e}')
plt.xlabel('C (mol/L)')
plt.ylabel('A')
plt.title("Courbe d'étalonnage")
plt.grid(True)
plt.show()

print(f"Coefficient de corrélation r = {r:.4f}")
