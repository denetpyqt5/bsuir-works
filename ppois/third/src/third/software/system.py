from ppois.third.src.third.hardware.memory import RAM
from ppois.third.src.third.software.base import Software


class OperatingSystem(Software):
    def __init__(self, name: str, version: str, size_gb: float, family: OSFamily):
        super().__init__(name, version, size_gb)
        self._family = family
        self._running_processes = []

    def boot(self, ram: RAM) -> str:
        ram.allocate_memory(2)
        return f"Загрузка {self._family.value} {self._name}..."

    def run_process(self, process_name: str, ram_needed: int, ram: RAM):
        ram.allocate_memory(ram_needed)
        self._running_processes.append(process_name)
        return f"Процесс {process_name} запущен."


class Driver(Software):
    def __init__(self, name: str, version: str, size_gb: float, target_device: str):
        super().__init__(name, version, size_gb)
        self._target_device = target_device

    def load(self) -> str:
        return f"Драйвер {self._name} для {self._target_device} загружен в ядро."


class Update(Software):
    def __init__(self, name: str, version: str, size_gb: float):
        super().__init__(name, version, size_gb)

    def apply(self, software: Software) -> str:
        software._version = self._version
        return f"Обновление {self._name} до версии {self._version} успешно применено."


class License:
    def __init__(self, license_key: str, expiration_date: datetime.date):
        self._license_key = license_key
        self._expiration_date = expiration_date

    def is_valid(self) -> bool:
        if self._expiration_date < datetime.date.today():
            raise PermissionDeniedError("Лицензия истекла.")
        return True
