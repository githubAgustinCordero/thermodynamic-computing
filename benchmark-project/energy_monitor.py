#!/usr/bin/env python3
"""
Monitor de energía para Raspberry Pi
Estima consumo energético durante la ejecución
"""

import subprocess
import time
import psutil
import os

class EnergyMonitor:
    """Monitor de consumo energético para Raspberry Pi"""

    def __init__(self):
        self.monitoring = False
        self.start_time = None
        self.start_energy = None
        self.process_name = None

    def get_cpu_power(self):
        """Obtener consumo de CPU (estimado en Watts)"""
        try:
            # Usar vcgencmd para obtener frecuencia de CPU
            result = subprocess.run(['vcgencmd', 'measure_clock', 'arm'],
                                  capture_output=True, text=True)
            if result.returncode == 0:
                # Frecuencia en Hz
                freq_line = result.stdout.strip()
                freq = float(freq_line.split('=')[1]) / 1e6  # MHz

                # Estimación simple: más frecuencia = más consumo
                # Raspberry Pi 4: ~5-15W dependiendo de carga
                base_power = 5.0  # Watts base
                power = base_power + (freq - 600) * 0.01  # Ajuste por frecuencia
                return max(5.0, min(15.0, power))
        except:
            pass

        # Fallback: estimación basada en uso de CPU
        cpu_percent = psutil.cpu_percent()
        return 5.0 + (cpu_percent / 100) * 10.0  # 5-15W

    def get_memory_power(self):
        """Obtener consumo de memoria (estimado)"""
        memory = psutil.virtual_memory()
        # Memoria consume ~20% del total en RPi
        return self.get_cpu_power() * 0.2 * (memory.percent / 100)

    def get_total_power(self):
        """Obtener consumo total estimado"""
        return self.get_cpu_power() + self.get_memory_power()

    def start_monitoring(self, process_name="benchmark"):
        """Iniciar monitoreo de energía"""
        self.process_name = process_name
        self.start_time = time.time()
        self.start_energy = 0.0  # Reiniciar contador
        self.monitoring = True
        print(f"🔋 Iniciando monitoreo energético para: {process_name}")

    def stop_monitoring(self):
        """Detener monitoreo y retornar energía consumida"""
        if not self.monitoring:
            return 0.0

        end_time = time.time()
        duration = end_time - self.start_time

        # Calcular energía consumida (Watt-seconds = Joules)
        avg_power = self.get_total_power()
        energy_consumed = avg_power * duration

        self.monitoring = False

        print(".2f"        print(".2f"
        return energy_consumed

    def get_current_power(self):
        """Obtener consumo actual"""
        return self.get_total_power()

    def get_system_info(self):
        """Obtener información del sistema"""
        try:
            # Obtener temperatura
            result = subprocess.run(['vcgencmd', 'measure_temp'],
                                  capture_output=True, text=True)
            temp = float(result.stdout.strip().split('=')[1].split("'")[0])
        except:
            temp = 0.0

        return {
            "cpu_power": self.get_cpu_power(),
            "memory_power": self.get_memory_power(),
            "total_power": self.get_total_power(),
            "temperature": temp,
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent
        }

def test_energy_monitor():
    """Función de prueba del monitor"""
    monitor = EnergyMonitor()

    print("🔍 Probando monitor de energía...")
    info = monitor.get_system_info()

    print(".2f"    print(".1f"    print(".1f"    print(".1f"
    # Prueba de monitoreo
    monitor.start_monitoring("test")
    time.sleep(2)
    energy = monitor.stop_monitoring()

    print(".3f"
if __name__ == "__main__":
    test_energy_monitor()</content>
<parameter name="filePath">/var/www/agubot.ddns.net/thermodynamic-computing/benchmark-project/energy_monitor.py