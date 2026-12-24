from dataclasses import dataclass, field
from .EntryAttributes import EntryAttributes
import time

@dataclass
class EntryMetadata:
    size : int = 0
    attributes : EntryAttributes = EntryAttributes.NORMAL
    creation_time : float = field(default_factory=time.time)
    modification_time : float = field(default_factory=time.time)
    access_time : float = field(default_factory=time.time)
    change_time : float = field(default_factory=time.time)

    def update_timestamps(self, *timestamps : str) -> None:
        now = time.time()

        for timestamp in timestamps:
            if timestamp not in ["creation_time", "modification_time", "access_time", "change_time"]:
                raise ValueError

        for timestamp in timestamps:        
            setattr(self, timestamp, now)


