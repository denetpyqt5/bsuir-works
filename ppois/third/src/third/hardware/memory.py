from ppois.third.src.third.exceptions import DiskSpaceError, MemoryOverflowError
from ppois.third.src.third.hardware.base import Component


class RAM(Component):
    def __init__(
        self,
        name: str,
        manufacturer: str,
        capacity_gb: int,
        speed_mhz: int,
        power_draw: int,
    ):
        super().__init__(name, manufacturer, power_draw)
        self._capacity_gb = capacity_gb
        self._speed_mhz = speed_mhz
        self._used_gb = 0

    def connect(self) -> str:
        return f"Планка памяти {self._name} ({self._capacity_gb}GB) установлена."

    def allocate_memory(self, size_gb: int):
        if self._used_gb + size_gb > self._capacity_gb:
            raise MemoryOverflowError("Не хватает оперативной памяти.")
        self._used_gb += size_gb

    def free_memory(self, size_gb: int):
        self._used_gb = max(0, self._used_gb - size_gb)


class Storage(Component):
    def __init__(
        self,
        name: str,
        manufacturer: str,
        capacity_gb: int,
        is_ssd: bool,
        power_draw: int,
    ):
        super().__init__(name, manufacturer, power_draw)
        self._capacity_gb = capacity_gb
        self._is_ssd = is_ssd
        self._used_space_gb = 0

    def connect(self) -> str:
        return (
            f"Накопитель {self._name} ({'SSD' if self._is_ssd else 'HDD'}) подключен."
        )

    def save_file(self, size_gb: int):
        if self._used_space_gb + size_gb > self._capacity_gb:
            raise DiskSpaceError(f"Недостаточно места на {self._name}.")
        self._used_space_gb += size_gb


class CloudStorage(Storage):
    def __init__(self, name: str, provider: str, capacity_gb: int):
        super().__init__(name, provider, capacity_gb, is_ssd=True, power_draw=0)
        self._provider = provider

    def connect(self) -> str:
        return f"Облачное хранилище {self._provider} доступно."

    def sync(self) -> str:
        return f"Синхронизация с {self._provider} завершена."
