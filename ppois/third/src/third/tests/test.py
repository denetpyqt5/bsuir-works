import unittest

from ppois.third.src.third.hardware.core import CPU, GPU, Motherboard
from ppois.third.src.third.hardware.memory import RAM, Storage
from ppois.third.src.third.hardware.power import PowerSupply
from ppois.third.src.third.software.apps import Game, Application
from ppois.third.src.third.software.security import Virus
from ppois.third.src.third.exceptions import (
    OverheatingError,
    IncompatibleSocketError,
    InsufficientPowerError,
    MemoryOverflowError,
    DiskSpaceError,
    VirusDetectedError
)


class TestComputerSimulator(unittest.TestCase):

    def setUp(self):
        self.cpu = CPU(name="Core i9", manufacturer="Intel", cores=8, frequency=3.5, socket="LGA1700", power_draw=125)
        self.gpu = GPU(name="RTX 4090", manufacturer="NVIDIA", vram=24, power_draw=450)
        self.ram = RAM(name="DDR5", manufacturer="Kingston", capacity_gb=16, speed_mhz=6000, power_draw=10)
        self.storage = Storage(name="NVMe SSD", manufacturer="Samsung", capacity_gb=1000, is_ssd=True, power_draw=5)
        self.psu = PowerSupply(name="SuperNOVA", manufacturer="EVGA", max_wattage=850)
        self.motherboard = Motherboard(name="Z790", manufacturer="ASUS", socket="LGA1700", power_draw=50)

    def test_cpu_overheating(self):
        with self.assertRaises(OverheatingError):
            self.cpu.heat_up(71.0)

    def test_incompatible_socket(self):
        wrong_cpu = CPU(name="Ryzen", manufacturer="AMD", cores=8, frequency=4.0, socket="AM5", power_draw=105)
        with self.assertRaises(IncompatibleSocketError):
            self.motherboard.install_component(wrong_cpu)

    def test_insufficient_power(self):
        with self.assertRaises(InsufficientPowerError):
            self.psu.check_power(900)

    def test_ram_memory_overflow(self):
        with self.assertRaises(MemoryOverflowError):
            self.ram.allocate_memory(20)

    def test_disk_space_error(self):
        with self.assertRaises(DiskSpaceError):
            self.storage.save_file(1500)

    def test_game_vram_requirement(self):
        game = Game(name="Cyberpunk", version="2.0", size_gb=70.0, min_gpu_vram=8)
        self.assertIn("запущена", game.launch(self.gpu))

        heavy_game = Game(name="Heavy Game", version="1.0", size_gb=100.0, min_gpu_vram=32)
        with self.assertRaises(MemoryOverflowError):
            heavy_game.launch(self.gpu)

    def test_virus_infection(self):
        bad_virus = Virus(name="WannaCry", version="1.0", size_gb=0.1, danger_level=10)
        app = Application(name="Word", version="2021", size_gb=2.0, is_heavy=False)

        with self.assertRaises(VirusDetectedError):
            bad_virus.infect(app)


if __name__ == '__main__':
    unittest.main()