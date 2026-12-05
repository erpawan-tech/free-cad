# Parameter summary (mm)

## Resulting envelope

- Cavity: 119.0 x 84.0, floor to mating plane 69.0
- Overall closed (without glands): 136.7 x 101.7 x 82.0
- Base height 72.0, lid rim 10.0, spigot below mating plane 3.0
- Standoff height 14.0, PCB underside at z=17.0, component top z=67.0
- PCB hole centres: X +/-39.75, Y +/-31.50
- Lid screw centres: X +/-63.33, Y +/-45.83 (spacing 126.66 x 91.66)
- PG9 axis height z=37.0 on the +X and -X walls

## Gasket

- Cord 2.00, groove 2.40 wide x 1.50 deep, compression 25 %
- Groove fill 87 % (cord area / groove area)
- Centre-line length 412.7 (cut length before splice allowance)

## Lid stiffness estimate (hand calculation, not FEA)

- Available squeeze: 0.50
- Mid-span bow with 0.3 N/mm gasket load: 0.12 (24 % of squeeze)
- Mid-span bow with 0.8 N/mm gasket load: 0.32 (63 % of squeeze)
- Total gasket reaction at 0.8 N/mm: 330 N, 83 N per screw

## Assumptions

1. The 50 mm assembly height is measured from the PCB underside and includes the board.
2. Underside leads/components are shorter than the 14 mm standoff.
3. Mounting holes are symmetrical and centred on the board.
4. The standoff height is set by the specified M2.5 x 15 screw; the floor is never drilled.

## Verify before manufacture

- PCB hole diameter (modelled 3.0), board thickness, and parts within the screw head keep-out (dia 6.0).
- Insert datasheets: M2.5 bore 3.6 x length 5.0; M3 bore 4.0 x length 5.7.
- PG9 gland datasheet: panel hole 15.5, thread length 8.0, nut across corners 22.0, allowed wall thickness 3.0.
- Gland height against actual terminal positions.
- Gasket material, hardness, load/deflection curve, compression set, splice method.

## All input parameters

| Name | Value |
|---|---|
| pcb_length | 89.0 |
| pcb_width | 74.0 |
| pcb_assembly_height | 50.0 |
| hole_spacing_x | 79.5 |
| hole_spacing_y | 63.0 |
| pcb_thickness | 1.6 |
| pcb_hole_dia | 3.0 |
| pcb_screw_dia | 2.5 |
| pcb_screw_length | 15.0 |
| pcb_washer_thickness | 0.5 |
| pcb_screw_head_keepout_dia | 6.0 |
| pcb_screw_head_keepout_h | 3.0 |
| pcb_screw_tip_clearance | 1.0 |
| pcb_min_underside_clearance | 6.0 |
| pcb_insert_hole_dia | 3.6 |
| pcb_insert_length | 5.0 |
| pcb_relief_dia | 2.9 |
| pillar_dia | 8.0 |
| pillar_foot_dia | 11.0 |
| pillar_foot_height | 2.0 |
| wall | 3.0 |
| floor | 3.0 |
| lid_panel | 3.0 |
| clearance_x | 15.0 |
| clearance_y | 5.0 |
| min_side_clearance | 5.0 |
| headroom | 5.0 |
| cavity_corner_r | 6.0 |
| bottom_edge_r | 2.0 |
| floor_inner_r | 2.0 |
| lid_top_edge_r | 1.5 |
| lid_ceiling_r | 2.0 |
| flange_height | 6.0 |
| cord_dia | 2.0 |
| groove_width | 2.4 |
| groove_depth | 1.5 |
| target_compression | 0.25 |
| groove_bottom_r | 0.3 |
| inner_land | 1.5 |
| outer_land | 1.8 |
| spigot_gap | 0.3 |
| spigot_width | 1.5 |
| spigot_depth | 3.0 |
| spigot_chamfer | 0.6 |
| lid_rim_height | 10.0 |
| lid_screw_dia | 3.0 |
| lid_screw_length | 12.0 |
| lid_clear_dia | 3.2 |
| cbore_dia | 6.5 |
| cbore_depth | 3.4 |
| lid_insert_hole_dia | 4.0 |
| lid_insert_length | 5.7 |
| lid_insert_bore_extra | 0.5 |
| lid_relief_depth | 10.0 |
| boss_dia | 10.0 |
| groove_to_insert_web | 2.0 |
| gland_hole_dia | 15.5 |
| gland_thread_length | 8.0 |
| gland_nut_across_corners | 22.0 |
| gland_height_above_pcb | 20.0 |
| gland_y | 0.0 |
| abs_modulus_mpa | 2100.0 |
| gasket_load_soft | 0.3 |
| gasket_load_firm | 0.8 |
| stl_linear_deflection | 0.05 |
| stl_angular_deflection | 0.35 |
