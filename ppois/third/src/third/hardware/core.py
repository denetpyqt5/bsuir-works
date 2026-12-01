from ppois.third.src.third.enums import PortType
from ppois.third.src.third.exceptions import (
    IncompatibleSocketError,
    MemoryOverflowError,
)
from ppois.third.src.third.hardware.base import Component


class CPU(Component):
    def __init__(
        self,
        name: str,
        manufacturer: str,
        cores: int,
        frequency: float,
        socket: str,
        power_draw: int,
    ):
        super().__init__(name, manufacturer, power_draw)
        self._cores = cores
        self._frequency = frequency
        self._socket = socket

    def connect(self) -> str:
        return f"Процессор {self._name} установлен в сокет {self._socket}."

    def compute(self, task_complexity: int) -> float:
        return task_complexity / (self._cores * self._frequency)


class GPU(Component):
    def __init__(self, name: str, manufacturer: str, vram: int, power_draw: int):
        super().__init__(name, manufacturer, power_draw)
        self._vram = vram

    def connect(self) -> str:
        return f"Видеокарта {self._name} установлена в слот PCIe."

    def render_frame(self, resolution: str) -> str:
        if self._vram < 4 and resolution == "4K":
            raise MemoryOverflowError("Недостаточно видеопамяти для 4K.")
        return f"Кадр {resolution} отрендерен на {self._name}."


class Motherboard(Component):
    def __init__(self, name: str, manufacturer: str, socket: str, power_draw: int):
        super().__init__(name, manufacturer, power_draw)
        self._socket = socket
        self._installed_components = []
        self._ports = []

    def connect(self) -> str:
        return f"Материнская плата {self._name} установлена в корпус."

    def install_component(self, component: Component):
        if isinstance(component, CPU) and component._socket != self._socket:
            raise IncompatibleSocketError(
                f"Сокет процессора ({component._socket}) не подходит к плате ({self._socket})."
            )
        self._installed_components.append(component)

    def add_port(self, port_type: PortType):
        self._ports.append(port_type)
