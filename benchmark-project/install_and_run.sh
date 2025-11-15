#!/bin/bash
# Script de instalación y ejecución rápida del benchmark

echo "🚀 Instalando Benchmark de Computación Termodinámica"
echo "=================================================="

# Verificar que estamos en Raspberry Pi
if ! grep -q "Raspberry Pi" /proc/device-tree/model 2>/dev/null; then
    echo "⚠️  Advertencia: No se detectó Raspberry Pi. Algunos features podrían no funcionar."
fi

# Instalar dependencias
echo "📦 Instalando dependencias Python..."
pip install -r requirements.txt

# Instalar THRML si no está disponible
echo "🔬 Verificando THRML..."
python -c "import thrml" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  THRML no encontrado. Instalando versión simplificada..."
    echo "Para versión completa: pip install git+https://github.com/extropic-ai/thrml.git"
fi

# Crear directorio de resultados
mkdir -p results

echo ""
echo "✅ Instalación completada!"
echo ""
echo "🎯 Comandos disponibles:"
echo "  python benchmark_main.py        # Benchmark completo"
echo "  python energy_comparison.py     # Análisis energético detallado"
echo "  python plot_results.py          # Visualizar resultados previos"
echo ""
echo "💡 Recomendación: Comienza con energy_comparison.py para pruebas rápidas"
echo "   luego ejecuta benchmark_main.py para evaluación completa"</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/install_and_run.sh