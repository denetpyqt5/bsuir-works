from enum import Enum


class ComponentType(Enum):
    CPU = "Процессор"
    GPU = "Видеокарта"
    RAM = "Оперативная память"
    STORAGE = "Накопитель"
    PSU = "Блок питания"


class OSFamily(Enum):
    WINDOWS = "Windows"
    LINUX = "Linux"
    MACOS = "macOS"


class PortType(Enum):
    USB = "USB"
    HDMI = "HDMI"
    ETHERNET = "Ethernet"
    AUDIO = "Audio"
