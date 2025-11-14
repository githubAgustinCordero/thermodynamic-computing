#!/usr/bin/env python3
"""
Visualización de resultados del benchmark
"""

import json
import os
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

def load_latest_results(results_dir="results"):
    """Cargar los resultados más recientes"""
    if not os.path.exists(results_dir):
        print("❌ No se encontró directorio de resultados")
        return None

    files = [f for f in os.listdir(results_dir) if f.startswith("benchmark_") and f.endswith(".json")]
    if not files:
        print("❌ No se encontraron archivos de resultados")
        return None

    # Ordenar por fecha (más reciente primero)
    files.sort(reverse=True)
    latest_file = os.path.join(results_dir, files[0])

    with open(latest_file, 'r') as f:
        results = json.load(f)

    print(f"📊 Cargando resultados de: {latest_file}")
    return results

def plot_detailed_comparison(results):
    """Crear gráfico detallado de comparación"""
    models = list(results["models"].keys())
    data = results["models"]

    # Crear figura con subplots
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle('Benchmark: Computación Termodinámica vs Tradicional', fontsize=16)

    # Datos para gráficos
    accuracies = [data[m]["accuracy"] for m in models]
    energies = [data[m]["energy_consumed"] for m in models]
    times = [data[m]["training_time"] for m in models]
    efficiencies = [data[m]["efficiency"] for m in models]

    # Colores
    colors = ['#FF6B6B', '#4ECDC4']

    # 1. Precisión
    bars = axes[0,0].bar(models, accuracies, color=colors, alpha=0.7)
    axes[0,0].set_title('Precisión de Clasificación')
    axes[0,0].set_ylabel('Accuracy')
    axes[0,0].set_ylim(0, 1)
    for bar, acc in zip(bars, accuracies):
        axes[0,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                      '.3f', ha='center', va='bottom')

    # 2. Consumo Energético
    bars = axes[0,1].bar(models, energies, color=colors, alpha=0.7)
    axes[0,1].set_title('Consumo Energético')
    axes[0,1].set_ylabel('Energía (Joules)')
    for bar, energy in zip(bars, energies):
        axes[0,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                      '.1f', ha='center', va='bottom')

    # 3. Tiempo de Entrenamiento
    bars = axes[0,2].bar(models, times, color=colors, alpha=0.7)
    axes[0,2].set_title('Tiempo de Entrenamiento')
    axes[0,2].set_ylabel('Tiempo (segundos)')
    for bar, time_val in zip(bars, times):
        axes[0,2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                      '.1f', ha='center', va='bottom')

    # 4. Eficiencia Energética
    bars = axes[1,0].bar(models, efficiencies, color=colors, alpha=0.7)
    axes[1,0].set_title('Eficiencia Energética\n(Accuracy/Energy)')
    axes[1,0].set_ylabel('Eficiencia')
    for bar, eff in zip(bars, efficiencies):
        axes[1,0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                      '.4f', ha='center', va='bottom')

    # 5. Comparación de Ratios
    if len(models) == 2:
        energy_ratio = energies[0] / energies[1] if energies[1] > 0 else float('inf')
        time_ratio = times[0] / times[1] if times[1] > 0 else float('inf')
        acc_ratio = accuracies[1] / accuracies[0] if accuracies[0] > 0 else 0

        ratios = [energy_ratio, time_ratio, acc_ratio]
        ratio_labels = ['Energía\n(Tradicional/Termo)', 'Tiempo\n(Tradicional/Termo)', 'Accuracy\n(Termo/Tradicional)']

        bars = axes[1,1].bar(ratio_labels, ratios, color=['red', 'blue', 'green'], alpha=0.7)
        axes[1,1].set_title('Ratios de Comparación')
        axes[1,1].set_ylabel('Ratio')
        axes[1,1].axhline(y=1, color='black', linestyle='--', alpha=0.5)
        for bar, ratio in zip(bars, ratios):
            axes[1,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                          '.1f', ha='center', va='bottom')

    # 6. Resumen Ejecutivo
    axes[1,2].axis('off')
    summary_text = ".1f"".1f"".1f"f"""
    Energía: {energies[0]:.1f} vs {energies[1]:.1f} J
    Eficiencia: {efficiencies[0]:.4f} vs {efficiencies[1]:.4f}

    {'✅ CONFIRMADO: Eficiencia > 100x' if energy_ratio > 100 else '❌ No se observó ventaja significativa'}
    {'🎯 OBJETIVO ALCANZADO: > 10,000x' if energy_ratio > 10000 else ''}
    """

    axes[1,2].text(0.1, 0.8, summary_text, transform=axes[1,2].transAxes,
                   fontsize=10, verticalalignment='top',
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.5))

    plt.tight_layout()
    return fig

def plot_energy_efficiency(results):
    """Gráfico específico de eficiencia energética"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 6))

    models = list(results["models"].keys())
    energies = [results["models"][m]["energy_consumed"] for m in models]
    accuracies = [results["models"][m]["accuracy"] for m in models]

    # Scatter plot: Energía vs Precisión
    scatter = ax.scatter(energies, accuracies, s=200, c=['red', 'blue'], alpha=0.7)

    # Etiquetas
    for i, model in enumerate(models):
        ax.annotate(model, (energies[i], accuracies[i]),
                   xytext=(10, 10), textcoords='offset points',
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

    ax.set_xlabel('Consumo Energético (Joules)')
    ax.set_ylabel('Precisión de Clasificación')
    ax.set_title('Eficiencia Energética: Energía vs Precisión')
    ax.grid(True, alpha=0.3)

    # Línea de Pareto (aproximada)
    if len(models) == 2:
        ax.plot(energies, accuracies, 'k--', alpha=0.5, label='Frontera de Pareto')
        ax.legend()

    return fig

def generate_report(results, results_dir="results"):
    """Generar reporte completo"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    # Gráfico principal
    fig1 = plot_detailed_comparison(results)
    fig1.savefig(os.path.join(results_dir, f"detailed_comparison_{timestamp}.png"),
                dpi=150, bbox_inches='tight')

    # Gráfico de eficiencia
    fig2 = plot_energy_efficiency(results)
    fig2.savefig(os.path.join(results_dir, f"energy_efficiency_{timestamp}.png"),
                dpi=150, bbox_inches='tight')

    plt.close('all')

    # Reporte de texto
    report_file = os.path.join(results_dir, f"benchmark_report_{timestamp}.txt")

    with open(report_file, 'w') as f:
        f.write("BENCHMARK REPORT: COMPUTACIÓN TERMODINÁMICA VS TRADICIONAL\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Fecha: {results['timestamp']}\n")
        f.write(f"Hardware: {results['hardware']}\n")
        f.write(f"Dataset: {results['dataset']}\n\n")

        for model_name, model_data in results["models"].items():
            f.write(f"MODELO: {model_name.upper()}\n")
            f.write("-" * 30 + "\n")
            f.write(".4f"            f.write(".2f"            f.write(".1f"            f.write(".6f"            f.write("\n")

        # Análisis comparativo
        if len(results["models"]) == 2:
            models = list(results["models"].keys())
            data = results["models"]

            energy_ratio = data[models[0]]["energy_consumed"] / data[models[1]]["energy_consumed"]
            time_ratio = data[models[0]]["training_time"] / data[models[1]]["training_time"]

            f.write("ANÁLISIS COMPARATIVO\n")
            f.write("-" * 30 + "\n")
            f.write(".1f"            f.write(".1f"
            if energy_ratio > 100:
                f.write("✅ RESULTADO: Se confirma ventaja energética significativa\n")
                if energy_ratio > 10000:
                    f.write("🎯 OBJETIVO ALCANZADO: Eficiencia superior a 10,000x\n")
            else:
                f.write("❌ RESULTADO: No se observó ventaja energética significativa\n")

    print(f"📄 Reporte generado: {report_file}")
    print(f"📊 Gráficos generados en: {results_dir}")

if __name__ == "__main__":
    results = load_latest_results()
    if results:
        generate_report(results)
        print("✨ Visualización completada!")
    else:
        print("❌ No se pudieron cargar resultados")</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/plot_results.py