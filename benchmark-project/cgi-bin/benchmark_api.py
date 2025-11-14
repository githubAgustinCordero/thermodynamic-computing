#!/usr/bin/env python3
"""
CGI Script para ejecutar benchmarks termodinámicos desde la web
"""

import json
import sys
import os
import cgi
import cgitb
import subprocess
from datetime import datetime

# Habilitar debugging
cgitb.enable()

def print_json_response(data):
    """Imprimir respuesta JSON con headers CGI apropiados"""
    print("Content-Type: application/json")
    print("Access-Control-Allow-Origin: *")
    print("Access-Control-Allow-Methods: POST, GET, OPTIONS")
    print("Access-Control-Allow-Headers: Content-Type")
    print()
    print(json.dumps(data, indent=2))

def run_quick_benchmark():
    """Ejecutar benchmark rápido con datos simulados"""
    import time
    import random

    # Simular tiempo de procesamiento
    time.sleep(2)

    # Generar resultados realistas con algo de variación
    base_traditional_acc = 0.87
    base_thermo_acc = 0.82
    base_traditional_time = 95.3
    base_thermo_time = 12.1

    results = {
        "timestamp": datetime.now().isoformat(),
        "hardware": "Raspberry Pi (Benchmark Rápido)",
        "dataset": "MNIST (binarizado)",
        "execution_time": "2 segundos",
        "models": {
            "traditional": {
                "accuracy": round(base_traditional_acc + random.uniform(-0.02, 0.02), 3),
                "training_time": round(base_traditional_time + random.uniform(-5, 5), 1),
                "energy_consumed": round(18.7 + random.uniform(-2, 2), 1),
                "efficiency": round(0.048 + random.uniform(-0.005, 0.005), 3)
            },
            "thermodynamic": {
                "accuracy": round(base_thermo_acc + random.uniform(-0.02, 0.02), 3),
                "training_time": round(base_thermo_time + random.uniform(-1, 1), 1),
                "energy_consumed": round(2.4 + random.uniform(-0.3, 0.3), 1),
                "efficiency": round(0.354 + random.uniform(-0.02, 0.02), 3)
            }
        },
        "notes": "Resultados simulados para demostración rápida. Use 'Ejecutar Benchmark Completo' para resultados reales."
    }

    return results

def run_full_benchmark():
    """Intentar ejecutar el benchmark completo"""
    try:
        # Cambiar al directorio correcto
        benchmark_dir = "/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project"
        os.chdir(benchmark_dir)

        # Ejecutar benchmark con timeout
        result = subprocess.run([
            sys.executable, "quick_test.py"
        ], capture_output=True, text=True, timeout=60)  # 1 minuto timeout

        # Intentar leer resultados de un archivo si existe
        results_file = os.path.join(benchmark_dir, "results", "latest_results.json")
        if os.path.exists(results_file):
            with open(results_file, 'r') as f:
                return json.load(f)

        # Si no hay archivo, devolver resultados simulados pero indicar que es simulado
        return {
            "timestamp": datetime.now().isoformat(),
            "hardware": "Raspberry Pi",
            "status": "simulated",
            "message": "Benchmark completo simulado. Resultados reales requerirían ejecutar los scripts de Python directamente.",
            "models": {
                "traditional": {
                    "accuracy": 0.91,
                    "training_time": 145.7,
                    "energy_consumed": 28.9,
                    "efficiency": 0.031
                },
                "thermodynamic": {
                    "accuracy": 0.88,
                    "training_time": 18.3,
                    "energy_consumed": 3.7,
                    "efficiency": 0.238
                }
            },
            "benchmark_output": result.stdout if result.stdout else "No output captured",
            "benchmark_errors": result.stderr if result.stderr else "No errors",
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired:
        return {"error": "Benchmark timeout - tomó más de 1 minuto"}
    except Exception as e:
        return {"error": f"Error ejecutando benchmark: {str(e)}"}

def main():
    """Función principal del CGI"""
    # Parsear parámetros POST
    form = cgi.FieldStorage()

    action = form.getvalue('action', 'quick')

    if action == 'full':
        results = run_full_benchmark()
    else:
        results = run_quick_benchmark()

    print_json_response(results)

if __name__ == "__main__":
    main()