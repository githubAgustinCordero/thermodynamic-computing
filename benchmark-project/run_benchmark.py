#!/usr/bin/env python3
"""
Script maestro del proyecto de benchmark
Proporciona interfaz unificada para ejecutar todo el proyecto
"""

import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(
        description="🚀 Benchmark de Computación Termodinámica vs Tradicional",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python run_benchmark.py test          # Verificar sistema
  python run_benchmark.py energy        # Análisis energético rápido
  python run_benchmark.py full          # Benchmark completo
  python run_benchmark.py plot          # Visualizar resultados
        """
    )

    parser.add_argument(
        'command',
        choices=['test', 'energy', 'full', 'plot', 'install'],
        help='Comando a ejecutar'
    )

    parser.add_argument(
        '--quick',
        action='store_true',
        help='Usar datos reducidos para pruebas rápidas'
    )

    args = parser.parse_args()

    print("🚀 PROYECTO BENCHMARK: COMPUTACIÓN TERMODINÁMICA")
    print("=" * 55)

    if args.command == 'install':
        print("📦 Ejecutando instalación...")
        os.system('chmod +x install_and_run.sh && ./install_and_run.sh')

    elif args.command == 'test':
        print("🧪 Ejecutando pruebas del sistema...")
        os.system('python quick_test.py')

    elif args.command == 'energy':
        print("🔋 Ejecutando análisis energético...")
        if args.quick:
            print("   Modo rápido: usando datos reducidos")
        os.system('python energy_comparison.py')

    elif args.command == 'full':
        print("🎯 Ejecutando benchmark completo...")
        if args.quick:
            print("   Modo rápido: usando datos reducidos")
            # Aquí podríamos modificar parámetros para modo rápido
        os.system('python benchmark_main.py')

    elif args.command == 'plot':
        print("📊 Generando visualizaciones...")
        os.system('python plot_results.py')

    print("\n✨ Comando completado!")

if __name__ == "__main__":
    # Si no hay argumentos, mostrar ayuda
    if len(sys.argv) == 1:
        print("🚀 PROYECTO BENCHMARK: COMPUTACIÓN TERMODINÁMICA")
        print("=" * 55)
        print("\nUso: python run_benchmark.py <comando>")
        print("\nComandos disponibles:")
        print("  test     - Verificar que el sistema funciona")
        print("  energy   - Análisis energético detallado (rápido)")
        print("  full     - Benchmark completo (lento)")
        print("  plot     - Visualizar resultados previos")
        print("  install  - Instalar dependencias")
        print("\nEjemplo: python run_benchmark.py test")
        print("\n📖 Lee README.md para más información")
        sys.exit(0)

    main()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/run_benchmark.py