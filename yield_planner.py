"""Deterministic crop/resource cycle yield and compound reinvestment planner."""

from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class CropSpec:
    name: str
    growth_hours: float
    seed_cost: float
    harvest_value: float

    @property
    def net_profit_per_hour(self) -> float:
        if self.growth_hours <= 0:
            raise ValueError("growth_hours must be positive")
        return (self.harvest_value - self.seed_cost) / self.growth_hours


def rank_crops_by_efficiency(crops: List[CropSpec]) -> List[Dict[str, float | str]]:
    ranked = sorted(crops, key=lambda c: c.net_profit_per_hour, reverse=True)
    return [
        {
            "name": c.name,
            "net_profit_per_hour": round(c.net_profit_per_hour, 4),
            "roi_multiple": round(c.harvest_value / c.seed_cost, 4) if c.seed_cost > 0 else 0.0,
        }
        for c in ranked
    ]
