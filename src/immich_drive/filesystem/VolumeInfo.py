from dataclasses import dataclass

@dataclass
class VolumeInfo:
    label : str
    total_size : int
    free_size : int

    @property
    def used_size(self) -> int:
        return self.total_size - self.free_size