from datetime import datetime

from ppois.third.src.third.exceptions import VirusDetectedError
from ppois.third.src.third.software.apps import Application
from ppois.third.src.third.software.base import Software


class Virus(Software):
    def __init__(self, name: str, version: str, size_gb: float, danger_level: int):
        super().__init__(name, version, size_gb)
        self._danger_level = danger_level

    def infect(self, application: Application) -> str:
        if self._danger_level > 5:
            raise VirusDetectedError(
                f"Вирус {self._name} повредил {application._name}!"
            )
        return f"Вирус {self._name} заразил {application._name}."


class Antivirus(Software):
    def __init__(
        self,
        name: str,
        version: str,
        size_gb: float,
        virus_database_date: datetime.date,
    ):
        super().__init__(name, version, size_gb)
        self._virus_database_date = virus_database_date

    def scan(self, virus: Virus) -> str:
        if virus._danger_level > 0:
            return f"Антивирус {self._name} обнаружил {virus._name} и удалил его."
        return "Угроз не найдено."
