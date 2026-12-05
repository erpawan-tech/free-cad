# Pump IoT waterproof enclosure

Parametric ABS enclosure for an 89 x 74 x 50 mm PCB assembly, with a silicone cord gasket, four M3 lid screws and two PG9 cable glands. Built with FreeCAD 26.3.

**Status: prototype design.** The geometry checks pass, but it has not been built or water tested. No IP rating is claimed.

## Folder contents

| Path | What it is |
|---|---|
| `macros/Generate_Enclosure.FCMacro` | Builds, validates, exports and takes screenshots |
| `scripts/enclosure_parameters.py` | **All editable dimensions** |
| `scripts/render_views.py` | Screenshot code, called by the macro |
| `output/Pump_IoT_Enclosure.FCStd` | Editable CAD document |
| `output/Bottom_Base.step`, `Top_Lid.step` | Separate parts |
| `output/Complete_Assembly.step` | Base and lid, closed |
| `output/Bottom_Base.stl`, `Top_Lid.stl` | Meshes; the lid is flipped to print outer face down |
| `output/Parameter_Summary.md` | Dimensions, gasket figures, assumptions |
| `output/Validation_Report.md` | Result of each geometry check |
| `screenshots/` | Closed, open, PCB fitted, gasket, screw points, glands, sections |

The PCB and gasket reference bodies are not included in any STEP or STL.

## Main dimensions (mm)

| Item | Value |
|---|---|
| Overall, without glands | 136.7 x 101.7 x 82 |
| Cavity | 119 x 84 |
| Wall / floor / lid centre panel | 3 / 3 / 3 |
| Lid rim depth | 10 |
| PCB hole centres | X ±39.75, Y ±31.5 |
| PCB standoff height | 14 |
| Lid screw centres | X ±63.33, Y ±45.83 |
| Gasket | 2.0 cord, 2.4 wide x 1.5 deep groove, 25 % compression |
| PG9 holes | 15.5 diameter, axis 37 above the outside bottom |

## Open and view

In FreeCAD choose **File > Open** and select `output/Pump_IoT_Enclosure.FCStd`. In the tree, expand **Enclosure**. Select a feature and press **Space** to show or hide it.

## Change dimensions and regenerate

1. Edit `scripts/enclosure_parameters.py` and save it.
2. Save any manual work under a new name. The macro closes the open `Pump_IoT_Enclosure` document and overwrites `output/` and `screenshots/`.
3. In FreeCAD choose **File > Open**, select `macros/Generate_Enclosure.FCMacro`, then choose **Macro > Execute macro**.

Or run it from PowerShell, in this folder:

```powershell
& "C:\Program Files\FreeCAD 26.3\bin\freecad.exe" "$PWD\macros\Generate_Enclosure.FCMacro"
```

`freecadcmd.exe` also works, but it takes no screenshots and the saved document will not keep colours or visibility.

After a run, check `output/Validation_Report.md`. The checks are written for this layout (89 x 74 x 50 envelope, four screws), so changing the PCB size will make the envelope check fail until it is updated in the macro.

### Direct editing in FreeCAD

The document keeps a boolean feature tree: `Bottom_Base_Solid` is the stock bodies minus the cutters. The two PG9 cutouts are ordinary cylinders, so their radius and position can be edited in the Data panel. The other features are fixed shapes; change them through the parameter file. `Parameter_Record` (spreadsheet) is a record only and does not drive the model.

## Verify before manufacture

| Item | Modelled value |
|---|---|
| PCB hole diameter | 3.0 |
| PCB thickness | 1.6 |
| 50 mm height measured from the PCB underside | assumed |
| Underside leads and parts | must be under 14 |
| Washer / screw head space around each PCB hole | 6.0 diameter |
| Screwdriver access to the PCB screws (no tall parts over the holes) | not checked |
| M2.5 insert hole x length | 3.6 x 5.0 |
| M3 insert hole x length | 4.0 x 5.7 |
| PG9 panel hole / thread length / nut across corners | 15.5 / 8 / 22 |
| Gland height against terminal positions | 20 above PCB underside |
| Gasket material, hardness, force and compression set | silicone, not selected |

## Hardware

- 4 x M2.5 x 15 PCB screws with washers, 4 x M2.5 threaded inserts
- 4 x M3 x 12 socket head lid screws, 4 x M3 threaded inserts
- 2 x PG9 cable glands with sealing washers and locknuts
- 2 mm silicone cord, about 413 mm plus splice allowance

## Known risks and limits

- **Lid bowing.** With only four screws, a rough beam estimate loses 24 % of the gasket squeeze at mid-span with a soft gasket (assumed 0.3 N/mm) and 63 % with a firmer one (0.8 N/mm). Use soft or sponge silicone and water test early.
- **Groove fill is 87 %.** A 2.5 mm groove gives more tolerance room.
- **Height.** The M2.5 x 15 screw sets the 14 mm standoff. An M2.5 x 8 screw would allow about 7 mm less height.
- **Moulding.** No draft angles are modelled; the corner bosses are thick and may sink.
- **3D printing.** FDM walls are often porous; seal them or use another process for water tests.
- Thermal behaviour and pressure venting were not analysed.

## Departures from the starting values

- Side clearance is 15 mm on the two gland walls (the 5 mm minimum is kept on the others) to leave room for gland threads and wiring.
- The top of the base has an outward flange, because a 3 mm wall cannot hold a 2.4 mm groove.
- The lid rim is 10 mm deep for stiffness and screw recesses; the centre panel stays 3 mm.
