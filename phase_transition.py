#!/usr/bin/env python3
"""
Modelo Ising 2D con transición de fase
Simula un grid de spins y calcula magnetización vs temperatura
"""

import jax
import jax.numpy as jnp
from thrml import SpinNode, Block, SamplingSchedule, sample_states
from thrml.models import IsingEBM, IsingSamplingProgram, hinton_init

print("🔬 Simulación de Transición de Fase en Modelo Ising 2D\n")

# Parámetros
grid_size = 10  # 10x10 grid
coupling = 1.0  # Acoplamiento ferromagnético
temperatures = [0.5, 1.0, 2.0, 2.27, 3.0, 4.0]  # 2.27 es crítica

print(f"📊 Grid: {grid_size}x{grid_size} = {grid_size**2} spins")
print(f"🌡️ Temperaturas a simular: {temperatures}")
print(f"⚠️  Temperatura crítica teórica: 2.269 (transición de fase)\n")

# Crear grid 2D de spins
nodes = [[SpinNode() for _ in range(grid_size)] for _ in range(grid_size)]
flat_nodes = [node for row in nodes for node in row]

# Conectar vecinos (condiciones de frontera periódicas)
edges = []
for i in range(grid_size):
    for j in range(grid_size):
        # Vecino derecho (periódico)
        edges.append((nodes[i][j], nodes[i][(j+1) % grid_size]))
        # Vecino abajo (periódico)
        edges.append((nodes[i][j], nodes[(i+1) % grid_size][j]))

print(f"🔗 Total de conexiones: {len(edges)}")

# Parámetros del modelo
biases = jnp.zeros(len(flat_nodes))
weights = jnp.ones(len(edges)) * coupling

# Coloreo de dos colores (tablero de ajedrez)
even_nodes = [nodes[i][j] for i in range(grid_size) for j in range(grid_size) if (i+j) % 2 == 0]
odd_nodes = [nodes[i][j] for i in range(grid_size) for j in range(grid_size) if (i+j) % 2 == 1]

free_blocks = [Block(even_nodes), Block(odd_nodes)]
print(f"🎨 Bloques: {len(even_nodes)} nodos pares, {len(odd_nodes)} nodos impares\n")

# Simulación para cada temperatura
results = []

for temp in temperatures:
    beta = 1.0 / temp
    
    # Crear modelo con esta temperatura
    model = IsingEBM(flat_nodes, edges, biases, weights, beta)
    program = IsingSamplingProgram(model, free_blocks, clamped_blocks=[])
    
    # Inicializar y muestrear
    key = jax.random.key(42 + int(temp * 100))
    k_init, k_samp = jax.random.split(key, 2)
    init_state = hinton_init(k_init, model, free_blocks, ())
    
    # Schedule: más warmup y muestras para mejor estadística
    schedule = SamplingSchedule(n_warmup=500, n_samples=500, steps_per_sample=5)
    
    print(f"🌡️  T = {temp:.2f} (β = {beta:.3f})")
    print(f"   Generando {schedule.n_samples} muestras...")
    
    samples = sample_states(k_samp, program, schedule, init_state, [], [Block(flat_nodes)])
    
    # Convertir a +1/-1
    samples_pm = 2 * samples[0].astype(jnp.int8) - 1
    
    # Calcular magnetización por muestra
    magnetization = jnp.mean(samples_pm, axis=1)
    avg_mag = float(jnp.mean(jnp.abs(magnetization)))
    std_mag = float(jnp.std(magnetization))
    
    # Calcular energía promedio
    energies = []
    for sample in samples_pm[:100]:  # Tomar muestra para no saturar
        energy = 0
        for i in range(grid_size):
            for j in range(grid_size):
                idx = i * grid_size + j
                idx_right = i * grid_size + ((j+1) % grid_size)
                idx_down = ((i+1) % grid_size) * grid_size + j
                energy -= coupling * sample[idx] * (sample[idx_right] + sample[idx_down])
        energies.append(energy / len(flat_nodes))
    
    avg_energy = float(jnp.mean(jnp.array(energies)))
    
    # Determinar fase
    if temp < 2.27 and avg_mag > 0.5:
        phase = "🧲 FERROMAGNÉTICA (ordenado)"
    elif temp > 2.27 and avg_mag < 0.3:
        phase = "🌡️  PARAMAGNÉTICA (desordenado)"
    else:
        phase = "⚠️  TRANSICIÓN DE FASE"
    
    print(f"   |M| promedio: {avg_mag:.4f} ± {std_mag:.4f}")
    print(f"   E promedio: {avg_energy:.4f}")
    print(f"   Fase: {phase}\n")
    
    results.append({
        'temp': temp,
        'beta': beta,
        'mag': avg_mag,
        'energy': avg_energy,
        'phase': phase
    })

print("\n📊 RESUMEN DE RESULTADOS:")
print("="*70)
print(f"{'Temperatura':<12} {'β':<8} {'|M|':<10} {'Energía':<10} {'Fase':<30}")
print("="*70)
for r in results:
    print(f"{r['temp']:<12.2f} {r['beta']:<8.3f} {r['mag']:<10.4f} {r['energy']:<10.4f} {r['phase']:<30}")
print("="*70)

print("\n✨ Observaciones:")
print("   - A baja temperatura (T < Tc): spins se alinean → alta magnetización")
print("   - A alta temperatura (T > Tc): spins aleatorios → baja magnetización")
print("   - En Tc ≈ 2.27: transición de fase (2D Ising)")
print("\n🎓 Esto demuestra principios fundamentales de mecánica estadística!")
