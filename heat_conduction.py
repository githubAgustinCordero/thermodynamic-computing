#!/usr/bin/env python3
"""
Ejemplo de simulación de conducción de calor en 1D
Aplicación experimental de computación termodinámica
"""

import numpy as np

print("🔥 Iniciando simulación de conducción de calor en 1D\n")

# Parámetros físicos
L = 1.0  # Longitud del dominio
N = 50   # Número de puntos
dx = L / (N - 1)
dt = 0.0001  # Paso de tiempo
alpha = 0.01  # Difusividad térmica
steps = 1000  # Número de pasos

# Condiciones iniciales: caliente en el centro, frío en los extremos
T = np.zeros(N)
T[N//2 - 5:N//2 + 5] = 100.0  # Región caliente
T[0] = 0.0  # Extremo izquierdo frío
T[-1] = 0.0  # Extremo derecho frío

print(f"📊 Parámetros: L={L}, N={N}, dx={dx:.3f}, dt={dt}, alpha={alpha}")
print(f"   Condición inicial: T central = {T[N//2]:.1f}°C, extremos = {T[0]:.1f}°C")

# Función para un paso de integración (método explícito)
def heat_step(T, alpha, dt, dx):
    T_new = T.copy()
    for i in range(1, N-1):
        T_new[i] = T[i] + alpha * dt / dx**2 * (T[i+1] - 2*T[i] + T[i-1])
    return T_new

# Simulación
print("\n🌡️ Evolución temporal:")
temperatures = [T.copy()]
for step in range(steps):
    T = heat_step(T, alpha, dt, dx)
    if step % 100 == 0:
        avg_temp = np.mean(T)
        max_temp = np.max(T)
        print(f"   Paso {step:4d}: Temp promedio = {avg_temp:.2f}°C, máxima = {max_temp:.2f}°C")
    temperatures.append(T.copy())

print(f"\n📈 Simulación completada en {steps} pasos")

# Análisis final
final_T = temperatures[-1]
entropy_change = -np.sum(final_T * np.log(final_T + 1e-10))  # Entropía aproximada
print(f"\n🧮 Análisis termodinámico:")
print(f"   - Temperatura final promedio: {np.mean(final_T):.2f}°C")
print(f"   - Cambio de entropía aproximado: {entropy_change:.4f}")
print(f"   - Gradiente térmico máximo: {np.max(np.abs(np.gradient(final_T, dx))):.4f} °C/m")

# Visualización simple (texto)
print(f"\n🔍 Perfil de temperatura final:")
x = np.linspace(0, L, N)
for i in range(0, N, 5):
    bar = '█' * int(final_T[i] / 2)
    print(f"   x={x[i]:.2f}: {final_T[i]:5.1f}°C {bar}")

print("\n✨ ¡Simulación de conducción de calor completada!")
print("🌡️ Esto demuestra la difusión térmica como proceso termodinámico")