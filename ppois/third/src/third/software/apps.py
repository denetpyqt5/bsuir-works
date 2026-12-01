from ppois.third.src.third.exceptions import (
    ComponentNotFoundError,
    MemoryOverflowError,
    NetworkConnectionError,
)
from ppois.third.src.third.hardware.core import CPU, GPU
from ppois.third.src.third.hardware.memory import RAM
from ppois.third.src.third.software.base import Software


class Application(Software):
    def __init__(self, name: str, version: str, size_gb: float, is_heavy: bool):
        super().__init__(name, version, size_gb)
        self._is_heavy = is_heavy

    def execute(self, cpu: CPU, ram: RAM) -> str:
        ram_needed = 8 if self._is_heavy else 2
        ram.allocate_memory(ram_needed)
        cpu.compute(1000 if self._is_heavy else 100)
        return f"Приложение {self._name} выполняется."


class Browser(Application):
    def __init__(self, name: str, version: str, size_gb: float, engine: str):
        super().__init__(name, version, size_gb, is_heavy=True)
        self._engine = engine
        self._open_tabs = 0

    def open_tab(self, url: str) -> str:
        self._open_tabs += 1
        return f"Вкладка {url} открыта в {self._name}. Всего вкладок: {self._open_tabs}"


class Game(Application):
    def __init__(self, name: str, version: str, size_gb: float, min_gpu_vram: int):
        super().__init__(name, version, size_gb, is_heavy=True)
        self._min_gpu_vram = min_gpu_vram

    def launch(self, gpu: GPU) -> str:
        if gpu._vram < self._min_gpu_vram:
            raise MemoryOverflowError(
                f"Игре {self._name} нужно минимум {self._min_gpu_vram}GB видеопамяти."
            )
        return f"Игра {self._name} запущена на {gpu._name}."


class Database(Software):
    def __init__(self, name: str, version: str, size_gb: float):
        super().__init__(name, version, size_gb)
        self._tables = {}

    def create_table(self, table_name: str):
        self._tables[table_name] = []

    def insert_data(self, table_name: str, data: str):
        if table_name not in self._tables:
            raise ComponentNotFoundError("Таблица не найдена.")
        self._tables[table_name].append(data)


class Firewall(Software):
    def __init__(self, name: str, version: str, size_gb: float):
        super().__init__(name, version, size_gb)
        self._blocked_ips = set()

    def block_ip(self, ip: str):
        self._blocked_ips.add(ip)

    def check_ip(self, ip: str):
        if ip in self._blocked_ips:
            raise NetworkConnectionError(f"Доступ с IP {ip} заблокирован.")
