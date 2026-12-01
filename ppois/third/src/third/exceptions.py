class ComputerException(Exception):
    pass


class ComponentNotFoundError(ComputerException):
    pass


class InsufficientPowerError(ComputerException):
    pass


class OverheatingError(ComputerException):
    pass


class IncompatibleSocketError(ComputerException):
    pass


class MemoryOverflowError(ComputerException):
    pass


class DiskSpaceError(ComputerException):
    pass


class InvalidOSError(ComputerException):
    pass


class VirusDetectedError(ComputerException):
    pass


class NetworkConnectionError(ComputerException):
    pass


class PermissionDeniedError(ComputerException):
    pass


class InvalidHardwareConfigError(ComputerException):
    pass


class DriverNotFoundError(ComputerException):
    pass
