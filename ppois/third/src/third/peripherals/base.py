from abc import ABC, abstractmethod

from ppois.third.src.third.enums import PortType


class Peripheral(ABC):
    def __init__(self, name: str, interface: PortType):
        self._name = name
        self._interface = interface
        self._is_connected = False

    @abstractmethod
    def plug_in(self):
        pass
