from ppois.third.src.third.exceptions import PermissionDeniedError
from ppois.third.src.third.software.system import Driver, OperatingSystem


class User:
    def __init__(self, username: str, password_hash: str, is_admin: bool):
        self._username = username
        self._password_hash = password_hash
        self._is_admin = is_admin

    def login(self, password_hash: str) -> str:
        if self._password_hash != password_hash:
            raise PermissionDeniedError("Неверный пароль.")
        return f"Пользователь {self._username} вошел в систему."

    def request_admin_rights(self) -> str:
        if not self._is_admin:
            raise PermissionDeniedError("У вас нет прав администратора.")
        return "Права администратора подтверждены."


class SystemAdministrator(User):
    def __init__(self, username: str, password_hash: str, root_level: int):
        super().__init__(username, password_hash, is_admin=True)
        self._root_level = root_level

    def install_driver(self, driver: Driver) -> str:
        return f"Администратор {self._username} установил {driver.load()}"

    def kill_process(self, process_name: str, os: OperatingSystem) -> str:
        if process_name in os._running_processes:
            os._running_processes.remove(process_name)
            return f"Процесс {process_name} принудительно завершен."
        return f"Процесс {process_name} не найден."
