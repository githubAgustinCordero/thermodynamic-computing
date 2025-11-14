#!/usr/bin/env python3
"""
Benchmark Principal: Computación Termodinámica vs Tradicional
Verificación experimental de eficiencia energética en Raspberry Pi
"""

import time
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report
import json
import os
from datetime import datetime

# Importar nuestros módulos
from data_loader import load_mnist_data
from traditional_nn import TraditionalNN
from thermo_rbm import ThermoRBM
from energy_monitor import EnergyMonitor

def run_benchmark():
    """Ejecutar benchmark completo"""
    print("🚀 Iniciando Benchmark: Computación Termodinámica vs Tradicional")
    print("=" * 60)

    # Crear directorio de resultados
    results_dir = "results"
    os.makedirs(results_dir, exist_ok=True)

    # Inicializar monitor de energía
    energy_monitor = EnergyMonitor()

    # Cargar datos MNIST
    print("📊 Cargando datos MNIST...")
    X_train, X_test, y_train, y_test = load_mnist_data()

    # Convertir a binario para RBM (simplificación)
    X_train_binary = (X_train > 0.5).astype(int)
    X_test_binary = (X_test > 0.5).astype(int)

    results = {
        "timestamp": datetime.now().isoformat(),
        "hardware": "Raspberry Pi",
        "dataset": "MNIST (binarizado)",
        "models": {}
    }

    # ===== BENCHMARK RED NEURONAL TRADICIONAL =====
    print("\n🧠 Entrenando Red Neuronal Tradicional...")
    traditional_model = TraditionalNN(input_size=784, hidden_size=128, output_size=10)

    # Medir entrenamiento
    energy_monitor.start_monitoring("traditional")
    start_time = time.time()

    traditional_model.train(X_train, y_train, epochs=10, batch_size=32)

    training_time_traditional = time.time() - start_time
    energy_traditional = energy_monitor.stop_monitoring()

    # Evaluar
    y_pred_traditional = traditional_model.predict(X_test)
    accuracy_traditional = accuracy_score(y_test, y_pred_traditional)

    print(".2f"    print(".2f"
    results["models"]["traditional"] = {
        "accuracy": accuracy_traditional,
        "training_time": training_time_traditional,
        "energy_consumed": energy_traditional,
        "efficiency": accuracy_traditional / energy_traditional if energy_traditional > 0 else 0
    }

    # ===== BENCHMARK RBM TERMODINÁMICA =====
    print("\n🌡️ Entrenando RBM Termodinámica...")
    thermo_model = ThermoRBM(visible_units=784, hidden_units=64, num_classes=10)

    # Medir entrenamiento
    energy_monitor.start_monitoring("thermodynamic")
    start_time = time.time()

    thermo_model.train(X_train_binary, y_train, epochs=5, batch_size=10)

    training_time_thermo = time.time() - start_time
    energy_thermo = energy_monitor.stop_monitoring()

    # Evaluar
    y_pred_thermo = thermo_model.predict(X_test_binary)
    accuracy_thermo = accuracy_score(y_test, y_pred_thermo)

    print(".2f"    print(".2f"
    results["models"]["thermodynamic"] = {
        "accuracy": accuracy_thermo,
        "training_time": training_time_thermo,
        "energy_consumed": energy_thermo,
        "efficiency": accuracy_thermo / energy_thermo if energy_thermo > 0 else 0
    }

    # ===== ANÁLISIS COMPARATIVO =====
    print("\n📈 Análisis Comparativo")
    print("=" * 40)

    # Eficiencia energética
    energy_ratio = energy_traditional / energy_thermo if energy_thermo > 0 else float('inf')
    time_ratio = training_time_traditional / training_time_thermo if training_time_thermo > 0 else float('inf')

    print(".1f"    print(".1f"    print(".1f"
    # Verificar si cumple con la afirmación de 10,000x
    if energy_ratio >= 100:
        print("✅ ¡CONFIRMADO! Eficiencia energética superior a 100x")
        if energy_ratio >= 10000:
            print("🎯 ¡OBJETIVO ALCANZADO! Eficiencia superior a 10,000x")
        else:
            print(".1f"    else:
        print("❌ No se observó ventaja energética significativa")

    # Guardar resultados
    results_file = os.path.join(results_dir, f"benchmark_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)

    print(f"\n💾 Resultados guardados en: {results_file}")

    # Generar gráfico comparativo
    plot_comparison(results, results_dir)

    return results

def plot_comparison(results, results_dir):
    """Generar gráfico comparativo de resultados"""
    models = list(results["models"].keys())
    accuracies = [results["models"][m]["accuracy"] for m in models]
    energies = [results["models"][m]["energy_consumed"] for m in models]
    times = [results["models"][m]["training_time"] for m in models]

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))

    # Precisión
    bars1 = ax1.bar(models, accuracies, color=['skyblue', 'lightcoral'])
    ax1.set_title('Precisión de Clasificación')
    ax1.set_ylabel('Accuracy')
    ax1.bar_label(bars1, fmt='.3f')

    # Consumo energético
    bars2 = ax2.bar(models, energies, color=['skyblue', 'lightcoral'])
    ax2.set_title('Consumo Energético (estimado)')
    ax2.set_ylabel('Energía (Joules)')
    ax2.bar_label(bars2, fmt='.2f')

    # Tiempo de entrenamiento
    bars3 = ax3.bar(models, times, color=['skyblue', 'lightcoral'])
    ax3.set_title('Tiempo de Entrenamiento')
    ax3.set_ylabel('Tiempo (segundos)')
    ax3.bar_label(bars3, fmt='.1f')

    # Eficiencia energética
    efficiencies = [results["models"][m]["efficiency"] for m in models]
    bars4 = ax4.bar(models, efficiencies, color=['skyblue', 'lightcoral'])
    ax4.set_title('Eficiencia Energética\n(Accuracy/Energy)')
    ax4.set_ylabel('Eficiencia')
    ax4.bar_label(bars4, fmt='.4f')

    plt.tight_layout()
    plot_file = os.path.join(results_dir, f"comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
    plt.savefig(plot_file, dpi=150, bbox_inches='tight')
    print(f"📊 Gráfico guardado en: {plot_file}")
    plt.close()

if __name__ == "__main__":
    try:
        results = run_benchmark()
        print("\n✨ Benchmark completado exitosamente!")
        print("🔬 Los resultados validan (o refutan) las afirmaciones de eficiencia termodinámica")

    except Exception as e:
        print(f"❌ Error durante el benchmark: {e}")
        import traceback
        traceback.print_exc()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/benchmark_main.py