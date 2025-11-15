#!/bin/bash
# Script auxiliar para ejecutar ejemplos de THRML

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}⚡ Computación Termodinámica - THRML${NC}\n"

# Verificar entorno virtual
if [ ! -d "venv" ]; then
    echo -e "${RED}❌ Entorno virtual no encontrado${NC}"
    echo "Ejecuta: python3 -m venv venv && source venv/bin/activate && pip install thrml jax"
    exit 1
fi

# Menú
echo -e "${YELLOW}Selecciona un ejemplo:${NC}"
echo "1) 🔗 Modelo Ising Básico (5 spins, ~5s)"
echo "2) 🌡️  Transición de Fase (10x10 grid, ~2-3 min)"
echo "3) 📚 Mostrar README"
echo "4) 🔧 Verificar instalación"
echo "5) 🚪 Salir"
echo

read -p "Opción: " choice

case $choice in
    1)
        echo -e "\n${GREEN}🚀 Ejecutando ejemplo básico...${NC}\n"
        source venv/bin/activate
        python example_ising.py
        ;;
    2)
        echo -e "\n${GREEN}🚀 Ejecutando simulación de transición de fase...${NC}"
        echo -e "${YELLOW}⏳ Esto puede tomar 2-3 minutos...${NC}\n"
        source venv/bin/activate
        python phase_transition.py
        ;;
    3)
        cat README.md
        ;;
    4)
        echo -e "\n${GREEN}🔧 Verificando instalación...${NC}\n"
        source venv/bin/activate
        echo "Python: $(python --version)"
        echo
        python -c "
import sys
try:
    import jax
    print(f'✅ JAX {jax.__version__}')
    import thrml
    print(f'✅ THRML instalado')
    import numpy as np
    print(f'✅ NumPy {np.__version__}')
    print(f'\n💚 Todo instalado correctamente')
except ImportError as e:
    print(f'❌ Error: {e}')
    sys.exit(1)
"
        ;;
    5)
        echo -e "${BLUE}👋 Hasta luego${NC}"
        exit 0
        ;;
    *)
        echo -e "${RED}❌ Opción inválida${NC}"
        exit 1
        ;;
esac
