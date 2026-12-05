# Validation report

FreeCAD 26.3.0, OpenCascade 8.0.2

**43 of 43 geometric checks passed.**

| Result | Check | Detail |
|---|---|---|
| PASS | Base is one valid solid | volume 151204 mm^3 |
| PASS | Base passes OpenCascade BOP check |  |
| PASS | Lid is one valid solid | volume 62096 mm^3 |
| PASS | Lid passes OpenCascade BOP check |  |
| PASS | PCB reference is one valid solid | volume 328915 mm^3 |
| PASS | PCB reference passes OpenCascade BOP check |  |
| PASS | Gasket reference is one valid solid | volume 1280 mm^3 |
| PASS | Gasket reference passes OpenCascade BOP check |  |
| PASS | No interference: Base / lid | 0.00000 mm^3 |
| PASS | No interference: Base / PCB | 0.00000 mm^3 |
| PASS | No interference: Lid / PCB | 0.00000 mm^3 |
| PASS | No interference: Base / installed gasket | 0.00000 mm^3 |
| PASS | No interference: Lid / installed gasket | 0.00000 mm^3 |
| PASS | PCB envelope is 89 x 74 x 50 | 89.00 x 74.00 x 50.00 |
| PASS | Four PCB pillars with bores at X=+/-39.75, Y=+/-31.5 | [(-39.75, -31.5), (-39.75, 31.5), (39.75, -31.5), (39.75, 31.5)] |
| PASS | M2.5 x 15 screw tip stays above floor | tip z=4.10, floor top z=3.00 |
| PASS | Floor unbroken under PCB pillars |  |
| PASS | PCB side clearance >= 5 mm | X 15.0, Y 5.0 |
| PASS | Lid at least 2 mm from PCB envelope anywhere (spigot) | minimum 3D distance 3.77 |
| PASS | 5 mm free space above highest component |  |
| PASS | Exactly four coaxial M3 lid holes and blind insert bosses | X=+/-63.33, Y=+/-45.83 |
| PASS | M3 x 12 engagement >= 1.5 x diameter | 5.40 mm |
| PASS | Groove open at every point of the loop | 720 samples |
| PASS | Groove floor solid around the whole loop |  |
| PASS | Inner mating land continuous |  |
| PASS | Outer mating land continuous |  |
| PASS | Lid compression face continuous over the gasket |  |
| PASS | Screw holes outside gasket, web >= 2 mm | 2.000 mm |
| PASS | Groove clear of PCB pillars | 54.14 mm |
| PASS | Lid hard stop = target compression | 25.0 % |
| PASS | PG9 opening through left (-X) wall | dia 15.5, axis z=37.0 |
| PASS | Gland left (-X): locknut and wrench envelopes free | 0.0000 mm^3 |
| PASS | Gland left (-X): gap from thread end to PCB >= 5 mm | 10.00 mm |
| PASS | PG9 opening through right (+X) wall | dia 15.5, axis z=37.0 |
| PASS | Gland right (+X): locknut and wrench envelopes free | 0.0000 mm^3 |
| PASS | Gland right (+X): gap from thread end to PCB >= 5 mm | 10.00 mm |
| PASS | No openings in the floor |  |
| PASS | No openings in the lid panel |  |
| PASS | Re-import Bottom_Base.step | 1 solid(s), 151204 mm^3 |
| PASS | Re-import Top_Lid.step | 1 solid(s), 62096 mm^3 |
| PASS | Re-import Enclosure_Assembly.step | 2 solid(s), 213300 mm^3 |
| PASS | Watertight mesh Bottom_Base.stl | 9880 facets |
| PASS | Watertight mesh Top_Lid.stl | 5040 facets |

## Build warnings

- None

## Not established by this model

- No IP65/IP67 rating is claimed; that needs testing of assembled parts with the real glands and gasket (IEC 60529).
- Lid bow figures are a beam estimate with assumed gasket loads (see Parameter_Summary.md).
- No draft angles are modelled; add them and review thick corner bosses (sink marks) with the moulder.
- FDM prints are usually porous; seal or use SLA/SLS/MJF before water testing.
- Thermal dissipation and pressure venting were not analysed.
