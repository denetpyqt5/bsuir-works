from ppois.third.src.third.enums import PortType
from ppois.third.src.third.exceptions import (
    InsufficientPowerError,
    InvalidHardwareConfigError,
    NetworkConnectionError,
)
from ppois.third.src.third.hardware.chassis import ComputerCase
from ppois.third.src.third.peripherals.base import Peripheral


class Monitor(Peripheral):
    def __init__(self, name: str, interface: PortType, resolution: str):
        super().__init__(name, interface)
        self._resolution = resolution

    def plug_in(self):
        self._is_connected = True
        return f"Монитор {self._name} ({self._resolution}) подключен."

    def display_image(self, image_data: str):
        if not self._is_connected:
            raise NetworkConnectionError("Монитор не подключен.")
        return f"Отображение: {image_data}"


class Laptop(ComputerCase):
    def __init__(self, name: str, manufacturer: str, battery_capacity_wh: int):
        super().__init__(name, manufacturer, "Laptop")
        self._battery_capacity_wh = battery_capacity_wh
        self._battery_level = 100

    def discharge(self, hours: int):
        self._battery_level -= hours * 10
        if self._battery_level <= 0:
            raise InsufficientPowerError("Ноутбук разрядился.")

    def charge(self):
        self._battery_level = 100


class Printer(Peripheral):
    def __init__(self, name: str, interface: PortType, ink_level: int):
        super().__init__(name, interface)
        self._ink_level = ink_level

    def plug_in(self):
        self._is_connected = True
        return f"Принтер {self._name} подключен."

    def print_document(self, document_name: str):
        if self._ink_level <= 0:
            raise InvalidHardwareConfigError("Закончились чернила.")
        self._ink_level -= 10
        return f"Документ {document_name} распечатан."


class Speaker(Peripheral):
    def __init__(self, name: str, interface: PortType, power_watts: int):
        super().__init__(name, interface)
        self._power_watts = power_watts

    def plug_in(self):
        self._is_connected = True
        return f"Колонки {self._name} подключены."

    def play_sound(self, sound_name: str) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Колонки не подключены.")
        return f"Воспроизведение: {sound_name}"
