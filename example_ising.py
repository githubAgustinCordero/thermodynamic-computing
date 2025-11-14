#!/usr/bin/env python3
"""
Ejemplo básico de Modelo Ising usando THRML
Crea una cadena de 5 spins y genera muestras
"""

import jax
import jax.numpy as jnp
from thrml import SpinNode, Block, SamplingSchedule, sample_states
from thrml.models import IsingEBM, IsingSamplingProgram, hinton_init

print("🔬 Iniciando simulación de Computación Termodinámica con THRML\n")

# Crear 5 nodos de spin conectados en cadena
print("📊 Creando modelo Ising con 5 spins en cadena...")
nodes = [SpinNode() for _ in range(5)]
edges = [(nodes[i], nodes[i+1]) for i in range(4)]

# Parámetros del modelo
biases = jnp.zeros((5,))  # Sin sesgo
weights = jnp.ones((4,)) * 0.5  # Acoplamiento ferromagnético
beta = jnp.array(1.0)  # Temperatura inversa

# Crear modelo Ising
model = IsingEBM(nodes, edges, biases, weights, beta)
print(f"✅ Modelo creado con {len(nodes)} nodos y {len(edges)} conexiones")

# Definir bloques para muestreo (coloreo de dos colores)
free_blocks = [Block(nodes[::2]), Block(nodes[1::2])]
program = IsingSamplingProgram(model, free_blocks, clamped_blocks=[])
print(f"🎨 Bloques configurados: {len(free_blocks[0])} spins pares, {len(free_blocks[1])} spins impares")

# Inicializar y muestrear
print("\n🎲 Inicializando estado y generando muestras...")
key = jax.random.key(42)
k_init, k_samp = jax.random.split(key, 2)
init_state = hinton_init(k_init, model, free_blocks, ())

# Configurar schedule: 100 warmup, 1000 muestras, 2 pasos entre muestras
schedule = SamplingSchedule(n_warmup=100, n_samples=1000, steps_per_sample=2)

# ¡Generar muestras!
samples = sample_states(k_samp, program, schedule, init_state, [], [Block(nodes)])

print(f"\n📈 Resultados:")
print(f"   - Forma de muestras: {samples[0].shape}")
print(f"   - Total de muestras: {samples[0].shape[0]}")
print(f"   - Spins por muestra: {samples[0].shape[1]}")

# Convertir a +1/-1 para análisis
samples_pm = 2 * samples[0].astype(jnp.int8) - 1

# Calcular magnetización promedio
magnetization = jnp.mean(samples_pm, axis=1)
avg_mag = jnp.mean(magnetization)

print(f"\n🧲 Análisis estadístico:")
print(f"   - Magnetización promedio: {avg_mag:.4f}")
print(f"   - Desviación estándar: {jnp.std(magnetization):.4f}")

# Mostrar algunas muestras
print(f"\n🔍 Primeras 10 configuraciones de spins:")
for i in range(min(10, len(samples_pm))):
    spins_str = ''.join(['↑' if s == 1 else '↓' for s in samples_pm[i]])
    mag = jnp.sum(samples_pm[i])
    print(f"   Muestra {i+1}: {spins_str} (M={mag:+2d})")

print("\n✨ ¡Simulación completada exitosamente!")
print("🌡️ Esto es computación termodinámica en acción")
