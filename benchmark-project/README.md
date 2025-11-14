# 🚀 Benchmark: Computación Termodinámica vs Tradicional
## Verificación Práctica de Eficiencia Energética

Este proyecto verifica experimentalmente las afirmaciones de que la **computación termodinámica puede ser hasta 10,000 veces más eficiente** que las GPUs tradicionales para tareas de IA.

### 🎯 Objetivo
Comparar el rendimiento energético entre:
- **Implementación Tradicional**: Red neuronal feedforward en CPU
- **Implementación Termodinámica**: Restricted Boltzmann Machine usando THRML

### 🧪 Metodología
1. **Problema**: Clasificación de dígitos MNIST (10 clases)
2. **Métricas**:
   - Tiempo de entrenamiento
   - Precisión de clasificación
   - Consumo energético estimado
   - Eficiencia energética (operaciones/Joule)

### 🖥️ Hardware
- **Raspberry Pi** (CPU limitada, sin GPU dedicada)
- **Simulación de GPU** mediante paralelización CPU
- **Medición de energía** usando `vcgencmd` (estimada)

### 📊 Resultados Esperados
- Comparación cuantitativa de eficiencia
- Validación de las afirmaciones de THRML
- Insights sobre escalabilidad en hardware termodinámico

### 🚀 Uso
```bash
# Instalar dependencias
pip install thrml jax numpy scikit-learn matplotlib

# Ejecutar benchmark completo
python benchmark_main.py

# Solo comparación energética
python energy_comparison.py

# Visualizar resultados
python plot_results.py
```

### 📁 Estructura
```
benchmark-project/
├── benchmark_main.py      # Script principal de comparación
├── traditional_nn.py      # Red neuronal tradicional
├── thermo_rbm.py         # RBM termodinámica
├── energy_monitor.py     # Monitoreo de energía
├── data_loader.py        # Carga de datos MNIST
├── plot_results.py       # Visualización de resultados
└── results/              # Resultados y gráficos
```

### 🔬 Hipótesis
Si las afirmaciones son correctas, esperamos ver:
- **10,000x menos consumo energético** para precisión similar
- **Diferente trade-off** entre tiempo y energía
- **Ventajas en problemas** con estructura probabilística

### ⚠️ Limitaciones
- Raspberry Pi tiene capacidad limitada
- Simulación vs hardware real termodinámico
- Estimaciones de energía (no medición directa)

### 🎮 Script Maestro
```bash
# Interfaz unificada para todo el proyecto
python run_benchmark.py <comando>

# Comandos disponibles:
# test    - Verificar sistema completo
# energy  - Análisis energético rápido
# full    - Benchmark completo
# plot    - Visualizar resultados
# install - Instalar dependencias
```

### 📊 Análisis Detallado
Lee `ANALYSIS.md` para un análisis preliminar detallado de los resultados esperados y metodología de evaluación.

---
*Proyecto experimental para validar las promesas de la computación termodinámica*</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/README.md