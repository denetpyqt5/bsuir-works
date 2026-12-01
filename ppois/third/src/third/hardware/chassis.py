from ppois.third.src.third.exceptions import (
    InvalidHardwareConfigError,
    NetworkConnectionError,
)
from ppois.third.src.third.hardware.base import Component


class ComputerCase(Component):
    def __init__(self, name: str, manufacturer: str, form_factor: str):
        super().__init__(name, manufacturer, 0)
        self._form_factor = form_factor
        self._installed_parts = []

    def connect(self) -> str:
        return f"Корпус {self._name} ({self._form_factor}) готов к сборке."

    def add_part(self, component: Component):
        if len(self._installed_parts) > 10:
            raise InvalidHardwareConfigError("В корпусе закончилось место.")
        self._installed_parts.append(component)


class Server(ComputerCase):
    def __init__(self, name: str, manufacturer: str, form_factor: str, rack_units: int):
        super().__init__(name, manufacturer, form_factor)
        self._rack_units = rack_units
        self._is_online = False

    def power_on(self):
        self._is_online = True
        return f"Сервер {self._name} запущен."

    def handle_request(self, request: str) -> str:
        if not self._is_online:
            raise NetworkConnectionError("Сервер выключен.")
        return f"Запрос '{request}' обработан сервером {self._name}."


class PCBuilder:
    def __init__(self):
        self._components = []

    def add_component(self, component: Component):
        self._components.append(component)

    def calculate_total_power(self) -> int:
        return sum(c._power_draw for c in self._components)

    def build(self) -> str:
        return f"Сборка завершена. Компонентов: {len(self._components)}."
