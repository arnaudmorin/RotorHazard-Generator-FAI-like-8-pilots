"""Heat generator for 8 pilots FAI-like Single and Double Elimination brackets."""

import logging
from typing import Any

from eventmanager import Evt
from HeatGenerator import HeatGenerator, HeatPlan, HeatPlanSlot, SeedMethod
from RHUI import UIField, UIFieldSelectOption, UIFieldType

logger = logging.getLogger(__name__)


def bracket_1e_8_fai(rhapi: Any) -> list[HeatPlan]:
    """Generate FAI-like single elimination bracket for 8 pilots."""
    return [
        # W1
        HeatPlan(
            rhapi.__("Race") + " 1",
            [
                HeatPlanSlot(SeedMethod.INPUT, 1),
                HeatPlanSlot(SeedMethod.INPUT, 4),
                HeatPlanSlot(SeedMethod.INPUT, 5),
                HeatPlanSlot(SeedMethod.INPUT, 8),
            ],
        ),
        # W2
        HeatPlan(
            rhapi.__("Race") + " 2",
            [
                HeatPlanSlot(SeedMethod.INPUT, 2),
                HeatPlanSlot(SeedMethod.INPUT, 3),
                HeatPlanSlot(SeedMethod.INPUT, 6),
                HeatPlanSlot(SeedMethod.INPUT, 7),
            ],
        ),
        HeatPlan(
            rhapi.__("Small Final"),
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 4, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 3, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 3, 1),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 4, 1),
            ],
        ),
        HeatPlan(
            rhapi.__("Final"),
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 1),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 1),
            ],
        ),
    ]


def bracket_2e_8_fai(rhapi: Any) -> list[HeatPlan]:
    """Generate FAI-like double elimination bracket for 8 pilots."""
    return [
        # W1
        HeatPlan(
            rhapi.__("Race") + " 1",
            [
                HeatPlanSlot(SeedMethod.INPUT, 1),
                HeatPlanSlot(SeedMethod.INPUT, 4),
                HeatPlanSlot(SeedMethod.INPUT, 5),
                HeatPlanSlot(SeedMethod.INPUT, 8),
            ],
        ),
        # W2
        HeatPlan(
            rhapi.__("Race") + " 2",
            [
                HeatPlanSlot(SeedMethod.INPUT, 2),
                HeatPlanSlot(SeedMethod.INPUT, 3),
                HeatPlanSlot(SeedMethod.INPUT, 6),
                HeatPlanSlot(SeedMethod.INPUT, 7),
            ],
        ),
        # L1
        HeatPlan(
            rhapi.__("Race") + " 3",
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 4, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 3, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 3, 1),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 4, 1),
            ],
        ),
        # W3
        HeatPlan(
            rhapi.__("Race") + " 4",
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 0),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 1),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 1),
            ],
        ),
        # L2
        HeatPlan(
            rhapi.__("Race") + " 5",
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 2),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 2),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 3, 3),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 4, 3),
            ],
        ),
        # Final
        HeatPlan(
            rhapi.__("Final"),
            [
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 3),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 3),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 1, 4),
                HeatPlanSlot(SeedMethod.HEAT_INDEX, 2, 4),
            ],
        ),
    ]


def bracket_1e_std(rhapi: Any, generate_args: dict[str, Any]) -> list[HeatPlan] | bool:
    """Generate standard single elimination bracket."""
    if "standard" not in generate_args:
        return False

    if generate_args["standard"] == "fai8":
        heats = bracket_1e_8_fai(rhapi)
    else:
        return False

    if "seed_offset" in generate_args:
        seed_offset = max(int(generate_args["seed_offset"]) - 1, 0)
        if seed_offset:
            for heat in heats:
                for slot in heat.slots:
                    if slot.method == SeedMethod.INPUT:
                        slot.seed_rank += seed_offset

    return heats


def bracket_2e_std(rhapi: Any, generate_args: dict[str, Any]) -> list[HeatPlan] | bool:
    """Generate standard double elimination bracket."""
    if "standard" not in generate_args:
        return False

    if generate_args["standard"] == "fai8":
        heats = bracket_2e_8_fai(rhapi)
    else:
        return False

    if "seed_offset" in generate_args:
        seed_offset = max(int(generate_args["seed_offset"]) - 1, 0)
        if seed_offset:
            for heat in heats:
                for slot in heat.slots:
                    if slot.method == SeedMethod.INPUT:
                        slot.seed_rank += seed_offset

    return heats


def register_handlers(args: dict[str, Any]) -> None:
    """Register heat generators with the RHAPI."""
    for generator in [
        HeatGenerator(
            "FAI-like bracket, single elimination (8 pilots)",
            bracket_1e_std,
            None,
            [
                UIField(
                    "standard",
                    "Spec",
                    UIFieldType.SELECT,
                    options=[
                        UIFieldSelectOption("fai8", "FAI-like, 4-up, 8-pilot"),
                    ],
                    value="fai8",
                ),
                UIField(
                    "seed_offset", "Seed from rank", UIFieldType.BASIC_INT, value=1
                ),
            ],
        ),
        HeatGenerator(
            "FAI-like bracket, double elimination (8 pilots)",
            bracket_2e_std,
            None,
            [
                UIField(
                    "standard",
                    "Spec",
                    UIFieldType.SELECT,
                    options=[
                        UIFieldSelectOption("fai8", "FAI-like, 4-up, 8-pilot"),
                    ],
                    value="fai8",
                ),
                UIField(
                    "seed_offset", "Seed from rank", UIFieldType.BASIC_INT, value=1
                ),
            ],
        ),
    ]:
        args["register_fn"](generator)


def initialize(rhapi: Any) -> None:
    """Initialize the plugin and register event handlers."""
    rhapi.events.on(Evt.HEAT_GENERATOR_INITIALIZE, register_handlers)
