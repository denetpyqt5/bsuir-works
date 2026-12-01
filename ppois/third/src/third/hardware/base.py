from abc import ABC, abstractmethod

from ppois.third.src.third.exceptions import OverheatingError


class Component(ABC):
    def __init__(self, name: str, manufacturer: str, power_draw: int):
        self._name = name
        self._manufacturer = manufacturer
        self._power_draw = power_draw
        self._temperature = 30.0

    def get_info(self) -> str:
        return f"{self._manufacturer} {self._name}"

    def heat_up(self, degrees: float):
        self._temperature += degrees
        if self._temperature > 90.0:
            raise OverheatingError(
                f"{self._name} перегрелся! Текущая температура: {self._temperature}°C"
            )

    @abstractmethod
    def connect(self) -> str:
        pass
