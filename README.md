# ⚡ Computación Termodinámica con THRML

Proyecto experimental de **computación termodinámica** usando la biblioteca THRML de Extropic AI.

## 🔬 ¿Qué es esto?

THRML (Thermodynamic Hypergraphical Model Library) es una biblioteca que simula **modelos probabilísticos gráficos** usando principios de termodinámica. En lugar de computación tradicional con transistores, modela sistemas físicos que buscan estados de mínima energía.

## 📦 Instalación

El entorno virtual ya está configurado con todas las dependencias:

```bash
# Activar el entorno virtual
cd /var/www/agubot.ddns.net/thermodynamic-computing
source venv/bin/activate

# Verificar instalación
python -c "import thrml; print('THRML instalado correctamente')"
```

### Dependencias instaladas:
- **Python 3.11.2**
- **JAX 0.8.0** - Framework de computación numérica acelerada
- **THRML 0.1.3** - Biblioteca de computación termodinámica
- **Equinox** - Utilidades para redes neuronales en JAX
- **NumPy, SciPy** - Computación científica

## 🚀 Ejemplos Disponibles

### 1. Modelo Ising Básico (`example_ising.py`)

Simulación simple de una cadena de 5 spins:

```bash
source venv/bin/activate
python example_ising.py
```

**Qué hace:**
- Crea un modelo Ising de 5 spins conectados en cadena
- Genera 1000 muestras usando Block Gibbs sampling
- Calcula magnetización y muestra configuraciones de spins
- Tiempo de ejecución: ~5 segundos

### 2. Transición de Fase (`phase_transition.py`)

Simulación avanzada de un grid 2D que demuestra transiciones de fase:

```bash
source venv/bin/activate
python phase_transition.py
```

**Qué hace:**
- Simula un grid de 10x10 spins (100 spins total)
- Evalúa 6 temperaturas diferentes
- Observa la **transición ferromagnética → paramagnética** en T≈2.27
- Calcula magnetización y energía para cada temperatura
- Tiempo de ejecución: ~2-3 minutos

**Resultados esperados:**
- **T < 2.27**: Alta magnetización (fase ferromagnética, spins alineados)
- **T ≈ 2.27**: Transición de fase (fluctuaciones grandes)
- **T > 2.27**: Baja magnetización (fase paramagnética, spins aleatorios)

## 📊 Conceptos Clave

### Modelo Ising
Sistema de spins binarios (+1/-1) con función de energía:
```
E(s) = -β (Σᵢ bᵢsᵢ + Σᵢⱼ Jᵢⱼsᵢsⱼ)
```
- **s**: Estados de spins
- **b**: Sesgos (biases)
- **J**: Acoplamientos entre spins vecinos
- **β**: Temperatura inversa (β = 1/T)

### Muestreo de Gibbs
Algoritmo MCMC que actualiza variables iterativamente según distribución de Boltzmann:
```
P(s) = exp(-βE(s)) / Z
```

### Block Gibbs
En lugar de actualizar un spin a la vez, actualiza **bloques completos** de spins independientes simultáneamente → mayor eficiencia.

## 🧪 Experimentos Sugeridos

1. **Variar temperatura** en `phase_transition.py`:
   - Modificar el array `temperatures` para explorar más puntos
   - Observar cómo cambia la magnetización

2. **Tamaño de grid**:
   - Cambiar `grid_size` (10 → 20, 30, etc.)
   - Sistemas más grandes muestran transiciones más nítidas

3. **Acoplamiento antiferromagnético**:
   - Cambiar `coupling = 1.0` → `coupling = -1.0`
   - Observar comportamiento opuesto (vecinos prefieren ser diferentes)

4. **Condiciones de frontera**:
   - Actualmente usa periódicas (toroide)
   - Probar fronteras abiertas o fijas

## 📚 Recursos

- **Documentación THRML**: https://docs.thrml.ai/
- **Repositorio GitHub**: https://github.com/extropic-ai/thrml
- **Ejemplos avanzados**: Ver notebooks en `examples/` del repo
- **Web interactiva**: http://agubot.ddns.net/thermodynamic-computing/

## 🎯 Aplicaciones

- **Optimización combinatoria** (TSP, Max-Cut, etc.)
- **Machine Learning** (Restricted Boltzmann Machines)
- **Física estadística** (transiciones de fase, fenómenos críticos)
- **Simulación de materiales** (magnetismo, sistemas de spins)

## 💡 Notas Técnicas

- **CPU vs GPU**: THRML usa JAX, que detecta automáticamente GPU si está disponible
- **Raspberry Pi**: En CPU ARM funciona correctamente pero más lento que en GPU
- **Memoria**: Modelos grandes (>100x100) pueden requerir mucha RAM
- **Convergencia**: Sistemas grandes necesitan más warmup y muestras

## 🔧 Troubleshooting

Si encuentras errores:

```bash
# Reactivar entorno
source venv/bin/activate

# Verificar instalación
pip list | grep -E "thrml|jax"

# Reinstalar si es necesario
pip install --upgrade thrml jax jaxlib
```

## 🌟 Créditos

- **THRML**: Desarrollado por Extropic AI
- **JAX**: Google Research
- **Proyecto**: Demo experimental de computación termodinámica

---

**Última actualización**: 31 de Octubre 2025
**Estado**: ✅ Funcional y probado en Raspberry Pi 4 (8GB)
