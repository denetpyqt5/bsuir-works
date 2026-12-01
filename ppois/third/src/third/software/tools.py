from ppois.third.src.third.exceptions import (
    ComponentNotFoundError,
    InsufficientPowerError,
)
from ppois.third.src.third.hardware.base import Component
from ppois.third.src.third.hardware.core import CPU, GPU
from ppois.third.src.third.hardware.memory import Storage
from ppois.third.src.third.hardware.power import PowerSupply
from ppois.third.src.third.software.base import Software


class DiagnosticTool(Software):
    def __init__(self, name: str, version: str, size_gb: float):
        super().__init__(name, version, size_gb)

    def check_temperature(self, component: Component) -> str:
        if component._temperature > 80:
            return f"ВНИМАНИЕ: {component._name} перегрет ({component._temperature}°C)!"
        return f"{component._name}: температура в норме ({component._temperature}°C)."

    def check_power(self, psu: PowerSupply, components: list) -> str:
        total_draw = sum(c._power_draw for c in components)
        try:
            psu.check_power(total_draw)
            return "Питания достаточно."
        except InsufficientPowerError as e:
            return str(e)


class Benchmark(Software):
    def __init__(self, name: str, version: str, size_gb: float):
        super().__init__(name, version, size_gb)

    def test_cpu(self, cpu: CPU) -> float:
        return cpu.compute(10000)

    def test_gpu(self, gpu: GPU) -> str:
        return gpu.render_frame("4K")


class Data:
    def __init__(self, file_name: str, size_gb: float):
        self._file_name = file_name
        self._size_gb = size_gb


class Backup:
    def __init__(self, id: int, source_data: Data):
        self._id = id
        self._source_data = source_data
        self._backup_data = None

    def create_copy(self, storage: Storage):
        storage.save_file(self._source_data._size_gb)
        self._backup_data = self._source_data

    def restore(self) -> Data:
        if not self._backup_data:
            raise ComponentNotFoundError("Резервная копия не найдена.")
        return self._backup_data
