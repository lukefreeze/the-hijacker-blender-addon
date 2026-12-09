# Screenshot helper for the docs. Run inside Blender (Python console):
#   exec(open(r"C:\Users\lukeb\Documents\BlenderTool\tools\hij_cap.py").read())
# then call:  job_probe()   (see the end of the file for the jobs)
import bpy, sys, os, math, time, traceback
import Racks, ui.mixer.mixer_hud as H
OUT = r"C:\Users\lukeb\Documents\BlenderTool\docs\images"
LOG = r"C:\Users\lukeb\Documents\BlenderTool\tools\_cap.log"
_log=[]
def P(*a):
    _log.append(" ".join(str(x) for x in a))
    try: open(LOG,"w").write("\n".join(_log))
    except Exception: pass

def node_area():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type=='NODE_EDITOR':
                return w,a,[r for r in a.regions if r.type=='WINDOW'][0]
def ov():
    w,a,r=node_area(); return dict(window=w,area=a,region=r)
def redraw():
    w,a,r=node_area(); a.tag_redraw()
    for ar in w.screen.areas: ar.tag_redraw()
def shot(name):
    p=os.path.join(OUT,name)
    with bpy.context.temp_override(**ov()):
        bpy.ops.screen.screenshot_area(filepath=p)
    P("shot",p)
def set_view(scale=None,sx=None,sy=None):
    if scale is not None: H.UI_SCALE=scale
    if sx is not None: H.SCROLL_X=sx
    if sy is not None: H.SCROLL_Y=sy
    redraw()
def maximize():
    w,a,r=node_area()
    if not bpy.context.screen.show_fullscreen:
        with bpy.context.temp_override(**ov()):
            bpy.ops.screen.screen_full_area()
    w,a,r=node_area()
    a.spaces[0].show_region_ui=False
    a.spaces[0].show_region_toolbar=False if hasattr(a.spaces[0],"show_region_toolbar") else None
    redraw()
def toggle_hud():
    with bpy.context.temp_override(**ov()):
        bpy.ops.vse.toggle_pb_gui()
def clear_racks():
    sc=bpy.context.scene
    while len(sc.pb_racks): sc.pb_racks.remove(0)
    while len(sc.pb_ai_racks): sc.pb_ai_racks.remove(0)
def add_rack(etype, chans=(0,)):
    sc=bpy.context.scene
    r=sc.pb_racks.add(); r.effect_type=etype; r.collapsed=False; r.group_idx=0
    Racks.init_rack_defaults(r)
    for c in chans: setattr(r,f"ch{c}",True)
    redraw(); return r
def add_ai(atype, chans=(0,)):
    sc=bpy.context.scene
    r=sc.pb_ai_racks.add(); r.ai_type=atype; r.group_idx=0
    for c in chans: setattr(r,f"ch{c}",True)
    redraw(); return r
# ---- timer-driven task queue so the HUD gets redrawn between steps
_q=[]
def queue(fn,delay=0.8): _q.append((fn,delay))
def _run():
    if not _q: P("queue done"); return None
    fn,delay=_q.pop(0)
    try: fn()
    except Exception: P("ERR",traceback.format_exc())
    return _q[0][1] if _q else 0.3
def go():
    if _q: bpy.app.timers.register(_run,first_interval=_q[0][1])
