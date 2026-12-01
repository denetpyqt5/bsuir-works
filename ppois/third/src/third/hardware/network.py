from ppois.third.src.third.exceptions import NetworkConnectionError
from ppois.third.src.third.hardware.base import Component


class NetworkAdapter(Component):
    def __init__(
        self,
        name: str,
        manufacturer: str,
        mac_address: str,
        speed_mbps: int,
        power_draw: int,
    ):
        super().__init__(name, manufacturer, power_draw)
        self._mac_address = mac_address
        self._speed_mbps = speed_mbps
        self._is_connected_to_network = False

    def connect(self) -> str:
        return f"Сетевой адаптер {self._name} установлен."

    def establish_connection(self):
        self._is_connected_to_network = True

    def send_packet(self, data_size_mb: int) -> str:
        if not self._is_connected_to_network:
            raise NetworkConnectionError("Нет подключения к сети.")
        return (
            f"Отправлено {data_size_mb}MB данных со скоростью {self._speed_mbps}Mbps."
        )


class Router:
    def __init__(self, name: str, ip_address: str):
        self._name = name
        self._ip_address = ip_address
        self._connected_devices = []

    def connect_device(self, adapter: NetworkAdapter):
        adapter.establish_connection()
        self._connected_devices.append(adapter)


class Network:
    def __init__(self, subnet: str):
        self._subnet = subnet
        self._connected_adapters = []

    def add_adapter(self, adapter: NetworkAdapter):
        self._connected_adapters.append(adapter)

    def ping(self, ip: str) -> str:
        for adapter in self._connected_adapters:
            if adapter._is_connected_to_network:
                return f"Ответ от {ip}: время=1мс"
        raise NetworkConnectionError("Сеть недоступна.")
