#!/usr/bin/env python3
"""
Comparación Energética Detallada
Mide consumo energético en tiempo real durante diferentes operaciones
"""

import time
import numpy as np
import matplotlib.pyplot as plt
from energy_monitor import EnergyMonitor
from data_loader import load_mnist_small
from traditional_nn import TraditionalNN
from thermo_rbm import ThermoRBM

def energy_comparison_test():
    """Comparación detallada de consumo energético"""
    print("🔋 ANÁLISIS ENERGÉTICO DETALLADO")
    print("=" * 50)

    monitor = EnergyMonitor()
    results = {}

    # Cargar datos pequeños para pruebas rápidas
    X_train, X_test, y_train, y_test = load_mnist_small(sample_size=500)

    # ===== PRUEBA 1: Forward Pass =====
    print("\n🔄 Prueba 1: Solo Forward Pass (Inferencia)")

    # Modelo tradicional
    trad_model = TraditionalNN(input_size=784, hidden_size=64, output_size=10)
    monitor.start_monitoring("traditional_forward")
    start_time = time.time()

    for _ in range(100):  # 100 inferencias
        trad_model.forward(X_test[:10])  # Batch de 10

    trad_forward_time = time.time() - start_time
    trad_forward_energy = monitor.stop_monitoring()

    # Modelo termodinámico
    thermo_model = ThermoRBM(visible_units=784, hidden_units=32, num_classes=10)
    monitor.start_monitoring("thermo_forward")
    start_time = time.time()

    for _ in range(100):  # 100 inferencias
        thermo_model.predict(X_test[:10])  # Batch de 10

    thermo_forward_time = time.time() - start_time
    thermo_forward_energy = monitor.stop_monitoring()

    results["forward"] = {
        "traditional": {"time": trad_forward_time, "energy": trad_forward_energy},
        "thermodynamic": {"time": thermo_forward_time, "energy": thermo_forward_energy}
    }

    print(".3f"    print(".3f"
    # ===== PRUEBA 2: Entrenamiento =====
    print("\n🎓 Prueba 2: Entrenamiento")

    # Modelo tradicional
    trad_model = TraditionalNN(input_size=784, hidden_size=64, output_size=10)
    monitor.start_monitoring("traditional_training")
    start_time = time.time()

    trad_model.train(X_train[:100], y_train[:100], epochs=3, batch_size=10, verbose=False)

    trad_train_time = time.time() - start_time
    trad_train_energy = monitor.stop_monitoring()

    # Modelo termodinámico
    thermo_model = ThermoRBM(visible_units=784, hidden_units=32, num_classes=10)
    monitor.start_monitoring("thermo_training")
    start_time = time.time()

    thermo_model.train(X_train[:100], y_train[:100], epochs=3, batch_size=10, verbose=False)

    thermo_train_time = time.time() - start_time
    thermo_train_energy = monitor.stop_monitoring()

    results["training"] = {
        "traditional": {"time": trad_train_time, "energy": trad_train_energy},
        "thermodynamic": {"time": thermo_train_time, "energy": thermo_train_energy}
    }

    print(".3f"    print(".3f"
    # ===== PRUEBA 3: Memoria =====
    print("\n🧠 Prueba 3: Uso de Memoria")

    import psutil
    process = psutil.Process()

    # Modelo tradicional
    trad_model = TraditionalNN(input_size=784, hidden_size=128, output_size=10)
    trad_memory_before = process.memory_info().rss / 1024 / 1024  # MB

    # Entrenar un poco
    trad_model.train(X_train[:50], y_train[:50], epochs=1, verbose=False)
    trad_memory_after = process.memory_info().rss / 1024 / 1024  # MB
    trad_memory_usage = trad_memory_usage

    # Modelo termodinámico
    thermo_model = ThermoRBM(visible_units=784, hidden_units=64, num_classes=10)
    thermo_memory_before = process.memory_info().rss / 1024 / 1024  # MB

    thermo_model.train(X_train[:50], y_train[:50], epochs=1, verbose=False)
    thermo_memory_after = process.memory_info().rss / 1024 / 1024  # MB
    thermo_memory_usage = thermo_memory_after - thermo_memory_before

    results["memory"] = {
        "traditional": {"usage": trad_memory_usage},
        "thermodynamic": {"usage": thermo_memory_usage}
    }

    print(".1f"    print(".1f"
    # ===== ANÁLISIS =====
    print("\n📊 ANÁLISIS ENERGÉTICO")
    print("=" * 30)

    # Eficiencias
    forward_energy_ratio = results["forward"]["traditional"]["energy"] / results["forward"]["thermodynamic"]["energy"]
    training_energy_ratio = results["training"]["traditional"]["energy"] / results["training"]["thermodynamic"]["energy"]

    print(".1f"    print(".1f"
    # Energía por operación
    trad_forward_per_op = results["forward"]["traditional"]["energy"] / 100
    thermo_forward_per_op = results["forward"]["thermodynamic"]["energy"] / 100

    trad_training_per_epoch = results["training"]["traditional"]["energy"] / 3
    thermo_training_per_epoch = results["training"]["thermodynamic"]["energy"] / 3

    print(".6f"    print(".6f"    print(".4f"    print(".4f"
    # Verificación de afirmaciones
    if forward_energy_ratio > 100:
        print("✅ FORWARD: Eficiencia > 100x confirmada")
    if training_energy_ratio > 100:
        print("✅ TRAINING: Eficiencia > 100x confirmada")
    if forward_energy_ratio > 10000 or training_energy_ratio > 10000:
        print("🎯 ¡OBJETIVO ALCANZADO! Eficiencia > 10,000x en alguna operación")

    # Guardar resultados
    import json
    from datetime import datetime

    results_file = f"results/energy_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)

    print(f"\n💾 Resultados guardados en: {results_file}")

    # Gráfico
    plot_energy_comparison(results)

    return results

def plot_energy_comparison(results):
    """Crear gráfico de comparación energética"""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    operations = ["forward", "training", "memory"]
    models = ["traditional", "thermodynamic"]
    colors = ['#FF6B6B', '#4ECDC4']

    # Energía por operación
    forward_energies = [results["forward"][m]["energy"] / 100 for m in models]  # por inferencia
    training_energies = [results["training"][m]["energy"] / 3 for m in models]  # por epoch
    memory_usages = [results["memory"][m]["usage"] for m in models]

    # Gráfico 1: Energía de Forward
    bars = axes[0].bar(models, forward_energies, color=colors, alpha=0.7)
    axes[0].set_title('Energía por Inferencia')
    axes[0].set_ylabel('Joules')
    for bar, energy in zip(bars, forward_energies):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.0001,
                    '.6f', ha='center', va='bottom', fontsize=8)

    # Gráfico 2: Energía de Training
    bars = axes[1].bar(models, training_energies, color=colors, alpha=0.7)
    axes[1].set_title('Energía por Epoch de Entrenamiento')
    axes[1].set_ylabel('Joules')
    for bar, energy in zip(bars, training_energies):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.001,
                    '.4f', ha='center', va='bottom', fontsize=8)

    # Gráfico 3: Memoria
    bars = axes[2].bar(models, memory_usages, color=colors, alpha=0.7)
    axes[2].set_title('Uso de Memoria')
    axes[2].set_ylabel('MB')
    for bar, mem in zip(bars, memory_usages):
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    '.1f', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig("results/energy_detailed_comparison.png", dpi=150, bbox_inches='tight')
    plt.close()

    print("📊 Gráfico de comparación energética guardado")

if __name__ == "__main__":
    try:
        results = energy_comparison_test()
        print("\n✨ Análisis energético completado!")
    except Exception as e:
        print(f"❌ Error en análisis energético: {e}")
        import traceback
        traceback.print_exc()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/energy_comparison.py