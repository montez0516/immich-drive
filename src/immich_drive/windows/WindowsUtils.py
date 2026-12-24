
WINDOWS_EPOCH_OFFSET = 11644473600
FILETIME_TICKS_PER_SECOND = 10_000_000

def unix_to_filetime(timestamp : float) -> int:
    return int(timestamp * FILETIME_TICKS_PER_SECOND) + (WINDOWS_EPOCH_OFFSET * FILETIME_TICKS_PER_SECOND)

ALLOCATION_UNIT_SIZE = 4096

def calculate_allocation_size(file_size: int, allocation_unit_size: int = ALLOCATION_UNIT_SIZE) -> int:
        return -(-file_size // allocation_unit_size) * allocation_unit_size