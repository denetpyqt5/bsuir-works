from ppois.third.src.third.hardware.memory import Storage


class Software:
    def __init__(self, name: str, version: str, size_gb: float):
        self._name = name
        self._version = version
        self._size_gb = size_gb
        self._is_installed = False

    def install(self, storage: Storage):
        if self._is_installed:
            return f"{self._name} уже установлен."
        storage.save_file(self._size_gb)
        self._is_installed = True
        return f"{self._name} v{self._version} установлен."
