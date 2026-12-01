from ppois.third.src.third.enums import PortType
from ppois.third.src.third.exceptions import NetworkConnectionError
from ppois.third.src.third.peripherals.base import Peripheral


class Keyboard(Peripheral):
    def plug_in(self):
        self._is_connected = True
        return f"Клавиатура {self._name} подключена через {self._interface.value}."

    def type_text(self, text: str) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Клавиатура не подключена.")
        return f"Введен текст: {text}"


class Mouse(Peripheral):
    def plug_in(self):
        self._is_connected = True
        return f"Мышь {self._name} подключена."

    def click(self) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Мышь не подключена.")
        return "Клик!"


class Scanner(Peripheral):
    def __init__(self, name: str, interface: PortType, resolution_dpi: int):
        super().__init__(name, interface)
        self._resolution_dpi = resolution_dpi

    def plug_in(self):
        self._is_connected = True
        return f"Сканер {self._name} подключен."

    def scan_document(self) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Сканер не подключен.")
        return f"Документ отсканирован в {self._resolution_dpi} dpi."


class Webcam(Peripheral):
    def __init__(self, name: str, interface: PortType, has_microphone: bool):
        super().__init__(name, interface)
        self._has_microphone = has_microphone

    def plug_in(self):
        self._is_connected = True
        return f"Веб-камера {self._name} подключена."

    def record_video(self, duration_sec: int) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Веб-камера не подключена.")
        return f"Записано {duration_sec} секунд видео."


class Microphone(Peripheral):
    def __init__(self, name: str, interface: PortType, sensitivity_db: int):
        super().__init__(name, interface)
        self._sensitivity_db = sensitivity_db

    def plug_in(self):
        self._is_connected = True
        return f"Микрофон {self._name} подключен."

    def record_audio(self) -> str:
        if not self._is_connected:
            raise NetworkConnectionError("Микрофон не подключен.")
        return f"Аудио записано с чувствительностью {self._sensitivity_db} dB."
