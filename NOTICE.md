# Attribution & License Notice

## Upstream Original Work
- **Project:** [HybridRobotics/berkeley-humanoid-lite](https://github.com/HybridRobotics/berkeley-humanoid-lite)
- **Original Authors:** Copyright (c) 2025, The Berkeley Humanoid Lite Project Developers
- **Original Code License:** MIT License — preserved verbatim in [`LICENCE`](LICENCE)
- **Original Hardware / Other Assets License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)

## Separate License for Modifications & Additions
- **Fork / Rebrand:** **ApexBiped-Lite** (`m-zeeshanbaitussalam/ApexBiped-Lite`)
- **Maintainer:** Muhammad Zeeshan (`m-zeeshanbaitussalam`)
- **License for Modifications & New Files:** Separate MIT License in [`LICENSE-MODIFICATIONS`](LICENSE-MODIFICATIONS)

### Summary of Modifications
- Added `tools/validate_motor_config.py` — detects non-RFC-8259 JSON tokens (`Infinity` / `-Infinity`) and safety warnings (`undervoltage_threshold == 0`, `overvoltage_threshold == 0`, missing position bounds) in `motor_configuration.json`.
- Added `tests/test_motor_config.py` and `.github/workflows/ci.yml`.
- Fixed broken `LICENSE` vs `LICENCE` reference and added dual-license attribution banner in `README.md`.
