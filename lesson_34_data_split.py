import numpy as np

rng = np.random.default_rng(42)
x = np.linspace(0, 10, 200)

noise = rng.normal(0, 1.5, 200)

y = 4 * x + 7 + noise

avg_value = np.mean(noise)
variance = np.mean((noise - avg_value)**2)
std = np.sqrt(variance)
std_2 = np.std(noise)
print(avg_value)