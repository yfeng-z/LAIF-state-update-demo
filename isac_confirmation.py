"""Causal walk/stand confirmation for a stream of fusion-model decisions."""

from typing import Optional


class IsacConfirmation:
    def __init__(self):
        self.state = None
        self.pending = 0
        self.last_sweep = None

    def update(self, sweep: int, walking: int, lidar_available: bool) -> Optional[int]:
        """Return None when no state has yet been established."""
        if walking not in (0, 1):
            raise ValueError("Walking decision must be 0 or 1")
        if self.last_sweep is not None:
            if sweep <= self.last_sweep:
                raise ValueError("Sweep decisions must arrive in ascending order")
            if sweep != self.last_sweep + 1:
                self.pending = 0
        self.last_sweep = sweep
        if lidar_available:
            self.state, self.pending = walking, 0
        elif walking == self.state:
            self.pending = 0
        else:
            self.pending += 1
            if self.pending == 2:
                self.state, self.pending = walking, 0
        return self.state
