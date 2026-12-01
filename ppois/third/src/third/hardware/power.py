from ppois.third.src.third.exceptions import InsufficientPowerError
from ppois.third.src.third.hardware.base import Component


class PowerSupply(Component):
    def __init__(self, name: str, manufacturer: str, max_wattage: int):
        super().__init__(name, manufacturer, 0)
        self._max_wattage = max_wattage

    def connect(self) -> str:
        return f"Блок питания {self._name} ({self._max_wattage}W) подключен к сети."

    def check_power(self, total_draw: int):
        if total_draw > self._max_wattage:
            raise InsufficientPowerError(
                f"БП не справляется. Нужно {total_draw}W, максимум {self._max_wattage}W."
            )
