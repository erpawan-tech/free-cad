# -*- coding: utf-8 -*-
"""Screenshot generation (FreeCAD GUI only). Called by Generate_Enclosure.FCMacro."""
import os

import FreeCAD as App
import FreeCADGui as Gui
import Part

V = App.Vector
GREY, LIGHT = (0.45, 0.50, 0.56), (0.78, 0.80, 0.84)
GREEN, ORANGE = (0.12, 0.55, 0.22), (0.92, 0.35, 0.08)
ISO = (-1, 1, -0.8)
TOP = (0, 0, -1)


def render(doc, folder, name, items, direction, size=(1600, 1200)):
    """Render (shape, colour) pairs in the scratch document to <name>.png."""
    for old in list(doc.Objects):
        doc.removeObject(old.Name)
    for i, (shape, color) in enumerate(items):
        obj = doc.addObject("Part::Feature", "p%d" % i)
        obj.Shape = shape
        vo = obj.ViewObject
        vo.ShapeColor = color
        vo.DisplayMode = "Flat Lines"
        vo.Selectable = False          # no hover highlight in the images
    doc.recompute()
    view = Gui.getDocument(doc.Name).activeView()
    view.setAnimationEnabled(False)
    view.setCameraType("Orthographic")
    z = -V(*direction)
    z.normalize()
    up = V(0, 0, 1) if abs(z.z) < 0.99 else V(0, 1, 0)
    x = up.cross(z)
    x.normalize()
    view.setCameraOrientation(App.Rotation(x, z.cross(x), z, "ZXY"))
    view.fitAll()
    Gui.updateGui()
    view.saveImage(os.path.join(folder, name + ".png"), size[0], size[1], "White")


def moved(shape, dz):
    s = shape.copy()
    s.translate(V(0, 0, dz))
    return s


def render_all(o, d, folder):
    os.makedirs(folder, exist_ok=True)
    base, lid, pcb, gk, free = [o[k].Shape.copy() for k in
                                ("base", "lid", "pcb", "gasket", "free")]
    H = d["H"]
    scratch = App.newDocument("view_tmp")   # one document reused for all images
    shot = lambda *a: render(scratch, folder, *a)
    closed = [(base, GREY), (lid, LIGHT)]

    shot("01_closed", closed, ISO)
    shot("02_lid_removed", [(base, GREY), (gk, ORANGE), (moved(lid, 75), LIGHT)], ISO)
    shot("03_pcb_installed", [(base, GREY), (pcb, GREEN), (gk, ORANGE)], (-1, 1, -1.4))

    shot("04a_gasket_groove_top", [(base, GREY), (gk, ORANGE)], TOP)
    shot("04b_lid_underside", [(lid, LIGHT)], (-0.6, 0.6, 1))
    clip = Part.makeBox(0.4, 14, 22, V(-0.2, d["cy"] - 5, H - 10))
    cut = lambda s: s.common(clip)
    shot("04c_seal_section_closed",
         [(cut(base), GREY), (cut(lid), LIGHT), (cut(gk), ORANGE)], (-1, 0, 0))
    lift = free.BoundBox.ZMax - H      # lid just touching the uncompressed cord
    shot("04d_seal_section_before_compression",
         [(cut(base), GREY), (cut(moved(lid, lift)), LIGHT), (cut(free), ORANGE)], (-1, 0, 0))

    shot("05a_screw_points_base", [(base, GREY)], TOP)
    shot("05b_screw_points_lid", [(lid, LIGHT)], TOP)

    shot("06a_gland_left", closed, (1, 0, 0))
    shot("06b_gland_right", closed, (-1, 0, 0))

    half = Part.makeBox(200, 100, 150, V(-100, 0, -5))
    shot("07_half_section",
         [(base.common(half), GREY), (lid.common(half), LIGHT),
          (pcb.common(half), GREEN), (gk.common(half), ORANGE)], (0, 1, 0))
    App.closeDocument(scratch.Name)
