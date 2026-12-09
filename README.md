# RotorHazard Generator for 8 Pilots FAI-like Brackets

![RHFest](https://github.com/arnaudmorin/RotorHazard-Generator-FAI-like-8-pilots/actions/workflows/rhfest.yaml/badge.svg)

Heat Generator plugin for 8 pilots FAI-like Single and Double Elimination brackets in RotorHazard.

This plugin provides FAI-like bracket structures for 8 pilots:
- Single elimination: 4 heats (2 winners bracket races, small final, final)
- Double elimination: 6 heats (3 winners bracket races, 2 lower bracket races, final)

## RHFest validation

RHFest v4 runs without Docker. The pre-commit hook uses an installed Python 3.15 interpreter. Run it from the repository root:

```bash
uvx --python 3.15 pre-commit run rhfest --all-files
```

### Reference

FAI Drone Sport Regulations: https://www.fai.org/sites/default/files/ciam/wcup_drones/sc4_vol_f9_dronesport_24_0.pdf
