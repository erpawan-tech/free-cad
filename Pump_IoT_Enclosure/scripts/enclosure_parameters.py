# -*- coding: utf-8 -*-
"""
Central parameter file for the Pump IoT enclosure (all lengths in mm).

Edit values here, then run macros/Generate_Enclosure.FCMacro again.
Coordinates: origin at the PCB centre in plan, Z=0 at the outside of the floor.
X = 89 mm PCB direction (PG9 glands on the -X and +X walls), Y = 74 mm direction.
"""

# =============================================================================
# PARAMETERS   ([V] = verify by measurement or datasheet before manufacture)
# =============================================================================
P = dict(
    # PCB (fixed by specification)
    pcb_length=89.0,
    pcb_width=74.0,
    pcb_assembly_height=50.0,      # [V] taken from PCB underside to highest part
    hole_spacing_x=79.5,
    hole_spacing_y=63.0,
    pcb_thickness=1.6,             # [V]
    pcb_hole_dia=3.0,              # [V] unknown, measure the board

    # PCB screws and inserts
    pcb_screw_dia=2.5,
    pcb_screw_length=15.0,
    pcb_washer_thickness=0.5,
    pcb_screw_head_keepout_dia=6.0,    # [V] washer/head footprint on the board
    pcb_screw_head_keepout_h=3.0,
    pcb_screw_tip_clearance=1.0,
    pcb_min_underside_clearance=6.0,   # [V] solder leads / underside parts
    pcb_insert_hole_dia=3.6,           # [V] insert datasheet
    pcb_insert_length=5.0,             # [V] insert datasheet
    pcb_relief_dia=2.9,
    pillar_dia=8.0,
    pillar_foot_dia=11.0,
    pillar_foot_height=2.0,

    # Housing
    wall=3.0,
    floor=3.0,
    lid_panel=3.0,
    clearance_x=15.0,              # gland walls: thread, locknut and wire bend
    clearance_y=5.0,
    min_side_clearance=5.0,
    headroom=5.0,                  # highest component to base/lid mating plane
    cavity_corner_r=6.0,
    bottom_edge_r=2.0,
    floor_inner_r=2.0,
    lid_top_edge_r=1.5,            # must leave a flat around the screw recess
    lid_ceiling_r=2.0,
    flange_height=6.0,             # vertical part of the base sealing flange

    # Gasket (silicone cord)
    cord_dia=2.0,                  # [V] gasket datasheet
    groove_width=2.4,              # [V]
    groove_depth=1.5,              # [V]
    target_compression=0.25,       # [V]
    groove_bottom_r=0.3,
    inner_land=1.5,
    outer_land=1.8,

    # Lid alignment spigot and stiff perimeter rim
    spigot_gap=0.3,
    spigot_width=1.5,
    spigot_depth=3.0,
    spigot_chamfer=0.6,
    lid_rim_height=10.0,           # deep rim limits bowing between the 4 screws

    # Lid screws (M3) and inserts
    lid_screw_dia=3.0,
    lid_screw_length=12.0,
    lid_clear_dia=3.2,
    cbore_dia=6.5,                 # [V] M3 socket head (ISO 4762: 5.5 dia, 3.0 high)
    cbore_depth=3.4,
    lid_insert_hole_dia=4.0,       # [V] insert datasheet
    lid_insert_length=5.7,         # [V] insert datasheet
    lid_insert_bore_extra=0.5,
    lid_relief_depth=10.0,         # total blind hole depth below mating plane
    boss_dia=10.0,
    groove_to_insert_web=2.0,

    # PG9 cable glands
    gland_hole_dia=15.5,           # [V] gland datasheet
    gland_thread_length=8.0,       # [V]
    gland_nut_across_corners=22.0, # [V] locknut / outside hex swing
    gland_height_above_pcb=20.0,   # [V] against terminal positions
    gland_y=0.0,

    # Engineering estimates (not geometry)
    abs_modulus_mpa=2100.0,        # [V]
    gasket_load_soft=0.3,          # [V] N/mm at target compression, soft/sponge
    gasket_load_firm=0.8,          # [V] N/mm at target compression, firmer solid

    # Mesh export
    stl_linear_deflection=0.05,
    stl_angular_deflection=0.35,
)
