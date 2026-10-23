import pytest
from yield_planner import CropSpec, rank_crops_by_efficiency


def test_rank_crops_by_efficiency():
    crops = [
        CropSpec("Wheat", growth_hours=4.0, seed_cost=10.0, harvest_value=26.0),
        CropSpec("Starfruit", growth_hours=12.0, seed_cost=400.0, harvest_value=750.0),
    ]
    ranked = rank_crops_by_efficiency(crops)
    assert ranked[0]["name"] == "Starfruit"
    assert ranked[0]["net_profit_per_hour"] > ranked[1]["net_profit_per_hour"]
    with pytest.raises(ValueError):
        _ = CropSpec("Bad", 0.0, 1.0, 2.0).net_profit_per_hour
