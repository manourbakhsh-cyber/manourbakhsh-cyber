#!/usr/bin/env python3
"""
Posithron Economic Model Exploratory Simulation — revised v0.3

This is an explanatory, off-chain simulation. It is NOT the Cosmos SDK
application, not CometBFT consensus code, and not a byte-for-byte replica of
the updated acquisition source.

The earlier version of this file included several assumptions that are not
part of the reviewed updated SubmitResult path (for example, phase derivation
from energy-peak timestamps, a network-activity Casimir formula, randomized
pairing, and a size penalty). Those assumptions have been removed.

The revised script separates the following topics so that it does not imply
that a single simulated number is a transferable token payment:
  1. The documented hash-derived phase input (0..90 degrees).
  2. Heisenberg cross-dampening as an isolated rule-level illustration.
  3. The Lambda minimum as an isolated computational floor illustration.
  4. The interference-based economic score (rewardInt) as a score only.
  5. The task-bounty transfer as a separate 70/30 conditional allocation.

Important modelling limitations:
  - AI-quality and energy inputs are kept in their supplied numeric scales.
    They are NOT normalized to a common 0..1 scale in this script.
  - The energy amount has no physical unit assigned here. Do not read it as
    kWh, Wh, or another physical unit.
  - The code-level input limits and normalization design remain open work.
  - Alpha, beta, and gamma in DEMO_CONFIG are illustrative scenario values,
    not assertions about the current on-chain parameter defaults.
  - Theta=0.7 and Lambda=0.6 are shown as documented parameter examples; the
    script expresses their thresholds on the 0..100-style comparison scale.
  - The source-level ordering and interaction of the Lambda floor and
    Heisenberg logic should be checked against the exact source revision before
    this script is used for parameter calibration. The two are intentionally
    demonstrated independently below.
  - Python float math.cos is used for readability. It is not the custom
    deterministic cosine implementation used in the updated source.
  - The modifiers are selectable scenario switches. Their activation
    conditions are not modelled as complete module state machines.
  - This script does not model token issuance, PSTN emissions, gas-fee burns,
    staking distributions, validator consensus, or real-world energy proof.

Dependencies:
  - Python 3.10+
  - matplotlib (optional; only required to save the chart)

Run:
  python simulation_v0.3.py
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from math import cos, radians, sqrt, trunc
from typing import Dict, Iterable, List, Tuple


@dataclass(frozen=True)
class SimulationConfig:
    """Illustrative model inputs; not a declaration of live chain defaults."""

    alpha: float = 0.5
    beta: float = 0.5
    gamma: float = 0.3
    theta: float = 0.7
    lambda_value: float = 0.6
    score_multiplier: int = 1000

    def validate(self) -> None:
        if self.alpha < 0 or self.beta < 0:
            raise ValueError("alpha and beta must be non-negative")
        if not 0 <= self.gamma <= 1:
            raise ValueError("gamma must be between 0 and 1")
        if self.theta < 0 or self.lambda_value < 0:
            raise ValueError("theta and lambda must be non-negative")
        if self.score_multiplier <= 0:
            raise ValueError("score_multiplier must be positive")


# Alpha, beta, and gamma are illustrative values for the demonstration only.
# Theta and Lambda are parameter examples described in the project's reviewed
# documentation; all values remain configurable here.
DEMO_CONFIG = SimulationConfig()


@dataclass(frozen=True)
class ScoreResult:
    ai_input: float
    energy_input: float
    phase_degrees: int
    base_component: float
    interference_component: float
    raw_score: float
    reward_score_x1000: int
