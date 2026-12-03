"""The import-linter contracts in pyproject.toml must cover every package."""

from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "morphdream"
CORE_CONTRACT = "core is dependency-free within morphdream"
IMAGINATION_CONTRACT = "imagination stays independent of simulation backends"


def _contracts() -> dict[str, dict]:
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    return {contract["name"]: contract for contract in config["tool"]["importlinter"]["contracts"]}


def _subpackages() -> set[str]:
    return {f"morphdream.{path.name}" for path in PACKAGE.iterdir() if (path / "__init__.py").is_file()}


def test_core_contract_forbids_every_other_morphdream_package() -> None:
    contract = _contracts()[CORE_CONTRACT]
    assert contract["source_modules"] == ["morphdream.core"]
    # Forbidding the root package does not work: import-linter then lets core
    # import its siblings. Every sibling must be listed, including new ones.
    assert "morphdream" not in contract["forbidden_modules"]
    assert set(contract["forbidden_modules"]) == _subpackages() - {"morphdream.core"}


def test_imagination_contract_forbids_simulation_backends() -> None:
    contract = _contracts()[IMAGINATION_CONTRACT]
    assert contract["source_modules"] == ["morphdream.imagination"]
    assert {"morphdream.sim", "mujoco", "mujoco_warp"} <= set(contract["forbidden_modules"])
