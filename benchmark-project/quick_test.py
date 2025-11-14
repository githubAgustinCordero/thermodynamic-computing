#!/usr/bin/env python3
"""
Prueba rápida del sistema de benchmark
Verifica que todos los componentes funcionan correctamente
"""

import sys
import time

def test_imports():
    """Probar imports básicos"""
    print("🔍 Probando imports...")
    try:
        import numpy as np
        print("✅ NumPy OK")
    except ImportError:
        print("❌ NumPy faltante")
        return False

    try:
        import matplotlib.pyplot as plt
        print("✅ Matplotlib OK")
    except ImportError:
        print("❌ Matplotlib faltante")
        return False

    try:
        from sklearn.datasets import load_digits
        print("✅ Scikit-learn OK")
    except ImportError:
        print("❌ Scikit-learn faltante")
        return False

    try:
        import psutil
        print("✅ Psutil OK")
    except ImportError:
        print("❌ Psutil faltante")
        return False

    # THRML es opcional
    try:
        import thrml
        print("✅ THRML OK (versión completa)")
        thrml_available = True
    except ImportError:
        print("⚠️  THRML no disponible (usando fallback)")
        thrml_available = False

    return True

def test_components():
    """Probar componentes del benchmark"""
    print("\n🔧 Probando componentes...")

    # Probar data loader
    try:
        from data_loader import load_mnist_small
        X_train, X_test, y_train, y_test = load_mnist_small(sample_size=100)
        print("✅ Data loader OK")
    except Exception as e:
        print(f"❌ Data loader error: {e}")
        return False

    # Probar energy monitor
    try:
        from energy_monitor import EnergyMonitor
        monitor = EnergyMonitor()
        info = monitor.get_system_info()
        print("✅ Energy monitor OK")
        print(".1f"    except Exception as e:
        print(f"❌ Energy monitor error: {e}")
        return False

    # Probar modelos
    try:
        from traditional_nn import TraditionalNN
        model = TraditionalNN(input_size=10, hidden_size=5, output_size=3)
        print("✅ Traditional NN OK")
    except Exception as e:
        print(f"❌ Traditional NN error: {e}")
        return False

    try:
        from thermo_rbm import ThermoRBM
        model = ThermoRBM(visible_units=10, hidden_units=5, num_classes=3)
        print("✅ Thermo RBM OK")
    except Exception as e:
        print(f"❌ Thermo RBM error: {e}")
        return False

    return True

def test_quick_benchmark():
    """Ejecutar benchmark muy rápido para verificar funcionamiento"""
    print("\n⚡ Ejecutando benchmark rápido...")

    from data_loader import load_mnist_small
    from traditional_nn import TraditionalNN
    from thermo_rbm import ThermoRBM
    from energy_monitor import EnergyMonitor

    # Datos muy pequeños
    X_train, X_test, y_train, y_test = load_mnist_small(sample_size=50)

    # Modelo tradicional
    trad_model = TraditionalNN(input_size=784, hidden_size=16, output_size=10)
    start_time = time.time()
    trad_model.train(X_train, y_train, epochs=1, batch_size=10, verbose=False)
    trad_time = time.time() - start_time
    trad_acc = trad_model.evaluate(X_test, y_test)

    # Modelo termodinámico
    thermo_model = ThermoRBM(visible_units=784, hidden_units=8, num_classes=10)
    start_time = time.time()
    thermo_model.train(X_train, y_train, epochs=1, batch_size=5, verbose=False)
    thermo_time = time.time() - start_time
    thermo_acc = thermo_model.evaluate(X_test, y_test)

    print(".3f"    print(".3f"
    # Comparación rápida
    time_ratio = trad_time / thermo_time if thermo_time > 0 else float('inf')
    print(".1f"
    return True

def main():
    """Función principal de prueba"""
    print("🧪 PRUEBA RÁPIDA DEL SISTEMA DE BENCHMARK")
    print("=" * 50)

    # Test 1: Imports
    if not test_imports():
        print("\n❌ Fallaron los imports básicos. Revisa requirements.txt")
        sys.exit(1)

    # Test 2: Componentes
    if not test_components():
        print("\n❌ Fallaron los componentes. Revisa la implementación")
        sys.exit(1)

    # Test 3: Benchmark rápido
    if not test_quick_benchmark():
        print("\n❌ Falló el benchmark rápido")
        sys.exit(1)

    print("\n🎉 ¡Todas las pruebas pasaron exitosamente!")
    print("\n🚀 El sistema está listo. Puedes ejecutar:")
    print("   python benchmark_main.py        # Benchmark completo")
    print("   python energy_comparison.py     # Análisis energético")
    print("\n💡 Nota: Los resultados reales dependerán del hardware")
    print("   y pueden diferir de las afirmaciones teóricas de 10,000x")

if __name__ == "__main__":
    main()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/quick_test.py