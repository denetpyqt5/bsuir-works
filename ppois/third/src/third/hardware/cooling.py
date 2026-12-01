from ppois.third.src.third.hardware.base import Component
from ppois.third.src.third.hardware.core import CPU


class ThermalPaste(Component):
    def __init__(self, name: str, manufacturer: str, conductivity: float):
        super().__init__(name, manufacturer, 0)
        self._conductivity = conductivity

    def connect(self) -> str:
        return f"Термопаста {self._name} нанесена."

    def apply_to(self, cpu: CPU):
        cpu.heat_up(-10.0)


class CoolingSystem(Component):
    def __init__(self, name: str, manufacturer: str, fan_count: int, power_draw: int):
        super().__init__(name, manufacturer, power_draw)
        self._fan_count = fan_count
        self._is_running = False

    def connect(self) -> str:
        return f"Кулер {self._name} с {self._fan_count} вентиляторами установлен."

    def start_cooling(self, component: Component) -> str:
        self._is_running = True
        component.heat_up(-15.0)
        return f"Охлаждение {self._name} активно. Температура снижена."


class Sensor(Component):
    def __init__(self, name: str, manufacturer: str, sensor_type: str, power_draw: int):
        super().__init__(name, manufacturer, power_draw)
        self._sensor_type = sensor_type

    def connect(self) -> str:
        return f"Датчик {self._name} ({self._sensor_type}) активирован."

    def read_data(self) -> float:
        return 25.0


class TemperatureSensor(Sensor):
    def __init__(self, name: str, manufacturer: str, power_draw: int):
        super().__init__(name, manufacturer, "Temperature", power_draw)

    def read_data(self) -> float:
        return 45.5


class FanSensor(Sensor):
    def __init__(self, name: str, manufacturer: str, power_draw: int):
        super().__init__(name, manufacturer, "Fan Speed", power_draw)

    def read_data(self) -> float:
        return 1200.0
