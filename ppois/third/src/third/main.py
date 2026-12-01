from enums import OSFamily
from exceptions import (
    IncompatibleSocketError,
    InsufficientPowerError,
    MemoryOverflowError,
    OverheatingError,
    PermissionDeniedError,
)
from hardware.chassis import ComputerCase
from hardware.cooling import CoolingSystem
from hardware.core import CPU, GPU, Motherboard
from hardware.memory import RAM, Storage
from hardware.power import PowerSupply
from software.apps import Game
from software.system import Driver, OperatingSystem
from users import SystemAdministrator

if __name__ == "__main__":
    print("=" * 50)
    print("ЗАПУСК ТЕСТОВОГО СЦЕНАРИЯ СБОРКИ КОМПЬЮТЕРА")
    print("=" * 50)

    print("\n--- 1. Создание комплектующих ---")
    cpu = CPU(
        name="Core i9",
        manufacturer="Intel",
        cores=8,
        frequency=3.5,
        socket="LGA1700",
        power_draw=125,
    )
    gpu = GPU(name="RTX 4090", manufacturer="NVIDIA", vram=24, power_draw=450)
    ram = RAM(
        name="DDR5",
        manufacturer="Kingston",
        capacity_gb=16,
        speed_mhz=6000,
        power_draw=10,
    )
    storage = Storage(
        name="NVMe SSD",
        manufacturer="Samsung",
        capacity_gb=1000,
        is_ssd=True,
        power_draw=5,
    )
    psu = PowerSupply(name="SuperNOVA", manufacturer="EVGA", max_wattage=850)
    motherboard = Motherboard(
        name="Z790", manufacturer="ASUS", socket="LGA1700", power_draw=50
    )
    case = ComputerCase(name="Dark Base", manufacturer="be quiet!", form_factor="ATX")

    print(f"Создан процессор: {cpu.get_info()}")
    print(f"Создана видеокарта: {gpu.get_info()}")

    print("\n--- 2. Сборка компьютера ---")
    try:
        motherboard.install_component(cpu)
        motherboard.install_component(ram)
        motherboard.install_component(gpu)
        print(motherboard.connect())
        case.add_part(motherboard)
        print(case.connect())
    except IncompatibleSocketError as e:
        print(f"Ошибка сборки: {e}")

    print("\n--- 3. Проверка блока питания ---")
    total_power = (
        cpu._power_draw
        + gpu._power_draw
        + ram._power_draw
        + storage._power_draw
        + motherboard._power_draw
    )
    try:
        psu.check_power(total_power)
        print(f"Питания достаточно. Потребление: {total_power}W из {psu._max_wattage}W")
    except InsufficientPowerError as e:
        print(f"Ошибка питания: {e}")

    print("\n--- 4. Установка ОС и софта ---")
    windows = OperatingSystem(
        name="Windows 11", version="23H2", size_gb=40.0, family=OSFamily.WINDOWS
    )
    windows.install(storage)
    print(windows.boot(ram))

    driver = Driver(
        name="NVIDIA Drivers", version="550.09", size_gb=1.5, target_device="RTX 4090"
    )
    driver.install(storage)
    print(driver.load())

    print("\n--- 5. Запуск игры и перегрев ---")
    cyberpunk = Game(name="Cyberpunk 2077", version="2.0", size_gb=70.0, min_gpu_vram=8)
    try:
        print(cyberpunk.launch(gpu))
        print(cyberpunk.execute(cpu, ram))
    except MemoryOverflowError as e:
        print(f"Ошибка памяти: {e}")

    print("\n--- 6. Тест системы охлаждения ---")
    cooler = CoolingSystem(
        name="NH-D15", manufacturer="Noctua", fan_count=2, power_draw=5
    )
    print(cooler.connect())

    print(f"Текущая температура CPU: {cpu._temperature}°C")
    try:
        cpu.heat_up(50.0)
        cpu.heat_up(20.0)
    except OverheatingError as e:
        print(f"КРИТИЧЕСКАЯ ОШИБКА: {e}")
        print("Запуск аварийного охлаждения...")
        cooler.start_cooling(cpu)
        print(f"Температура после охлаждения: {cpu._temperature}°C")

    print("\n--- 7. Действия администратора ---")
    admin = SystemAdministrator(
        username="root", password_hash="super_secret_hash", root_level=10
    )
    try:
        admin.login("wrong_password")
    except PermissionDeniedError as e:
        print(f"Отказ в доступе: {e}")

    print(admin.login("super_secret_hash"))
    print(admin.kill_process("Cyberpunk 2077", windows))

    print("\n" + "=" * 50)
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО УСПЕШНО")
    print("=" * 50)
