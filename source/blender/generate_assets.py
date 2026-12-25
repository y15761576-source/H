import bpy, math, os, json, zipfile
from mathutils import Vector
from math import sin, cos, pi

ROOT = os.path.abspath("build")
ASSETS = os.path.join(ROOT, "assets")
WORLDS = os.path.join(ASSETS, "worlds")
PROPS = os.path.join(ASSETS, "props")
PREVIEWS = os.path.join(ROOT, "previews")
os.makedirs(WORLDS, exist_ok=True); os.makedirs(PROPS, exist_ok=True); os.makedirs(PREVIEWS, exist_ok=True)

WORLD_DATA = [
("verdant_canopy",(0.08,0.32,0.16,1),(0.38,0.19,0.08,1),(0.22,0.55,0.20,1),"Jungle canopy"),
("sunscorched_dunes",(0.68,0.39,0.16,1),(0.42,0.23,0.10,1),(0.91,0.69,0.35,1),"Sandstone desert"),
("frostline_summit",(0.25,0.55,0.78,1),(0.12,0.27,0.43,1),(0.78,0.91,1,1),"Frozen alpine"),
("ember_foundry",(0.16,0.17,0.20,1),(0.08,0.09,0.12,1),(1.0,0.25,0.04,1),"Volcanic foundry"),
("cloudstep_isles",(0.48,0.70,0.88,1),(0.35,0.39,0.48,1),(0.94,0.77,0.45,1),"Floating islands"),
("coral_frontier",(0.04,0.43,0.48,1),(0.10,0.27,0.36,1),(0.98,0.39,0.29,1),"Coral coast"),
("moonlit_bamboo",(0.08,0.19,0.13,1),(0.18,0.25,0.18,1),(0.94,0.69,0.30,1),"Moonlit bamboo"),
("clockwork_harbor",(0.13,0.29,0.39,1),(0.35,0.22,0.12,1),(0.80,0.54,0.19,1),"Clockwork docks"),
("crystal_caverns",(0.22,0.12,0.42,1),(0.12,0.08,0.24,1),(0.22,0.87,0.95,1),"Crystal cave"),
("autumn_citadel",(0.48,0.19,0.08,1),(0.28,0.16,0.10,1),(0.91,0.51,0.12,1),"Autumn fortress"),
("neon_metro",(0.06,0.08,0.16,1),(0.12,0.15,0.23,1),(0.08,0.88,0.95,1),"Neon transit"),
("skybound_ruins",(0.55,0.53,0.43,1),(0.30,0.29,0.26,1),(0.86,0.78,0.57,1),"Highland ruins")
]

def clear_scene():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.materials, bpy.data.cameras, bpy.data.lights):
        pass

def mat(name, color, metallic=0.0, rough=0.7, emission=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=color; m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=color
    bs.inputs["Metallic"].default_value=metallic
    bs.inputs["Roughness"].default_value=rough
    if emission:
        emission_socket = bs.inputs.get("Emission Color") or bs.inputs.get("Emission")
        if emission_socket: emission_socket.default_value=color
        strength_socket = bs.inputs.get("Emission Strength")
        if strength_socket: strength_socket.default_value=emission
    return m

def cube(name, loc, scale, material, bevel=0.08):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name
    o.dimensions=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Soft_Edges","BEVEL"); mod.width=bevel; mod.segments=2
        # Weighted Normal omitted for Blender 3.x headless compatibility.
    return o

def ico(name, loc, scale, material, subdivisions=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, radius=1, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    if material:o.data.materials.append(material)
    return o

def cylinder(name, loc, radius, depth, material, vertices=12, rotation=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc, rotation=rotation or (0,0,0))
    o=bpy.context.object; o.name=name
    if material:o.data.materials.append(material)
    return o

def setup_camera():
    bpy.ops.object.camera_add(location=(13,-19,15)); cam=bpy.context.object
    target=Vector((0,4,0)); direction=target-cam.location
    cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
    cam.data.lens=42; bpy.context.scene.camera=cam
    bpy.ops.object.light_add(type='AREA', location=(1,-5,15)); key=bpy.context.object; key.data.energy=1900; key.data.shape='DISK'; key.data.size=10
    key.rotation_euler=(0,0,0)
    bpy.ops.object.light_add(type='AREA', location=(-10,5,8)); fill=bpy.context.object; fill.data.energy=900; fill.data.size=9
    fill.rotation_euler=(0,0,0)
    scene=bpy.context.scene
    engine_ids={item.identifier for item in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items}
    scene.render.engine='BLENDER_WORKBENCH'
    scene.display.shading.light='STUDIO'
    scene.display.shading.color_type='MATERIAL'
    scene.display.shading.show_shadows=True
    scene.display.shading.show_cavity=True
    scene.display.shading.cavity_type='WORLD'
    scene.display.shading.background_type='WORLD'
    scene.world.color=(0.12,0.12,0.12)
    scene.render.resolution_x=960; scene.render.resolution_y=640; scene.render.resolution_percentage=100
    scene.world.color=(0.12,0.12,0.12)
    scene.view_settings.view_transform='Standard'
    scene.render.image_settings.file_format='PNG'

def export_glb(path):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_apply=True)

manifest={"generator":"Blender Python","format":"GLB/glTF 2.0","worlds":[],"props":[],"notes":"Procedural first production batch. Static environment assets; character rigs and animation are a later batch."}
for idx,(slug,ground_c,trim_c,accent_c,label) in enumerate(WORLD_DATA):
    clear_scene()
    ground=mat(slug+"_Ground",ground_c); trim=mat(slug+"_Trim",trim_c,0.15); accent=mat(slug+"_Accent",accent_c,0.05,0.45,0.15)
    road=mat(slug+"_Runway",(0.12,0.13,0.16,1)); lane=mat(slug+"_Lane",(0.85,0.82,0.68,1))
    cube("Runway_Main",(0,5,-0.28),(7,42,0.55),road,0.12)
    for x in (-1.15,1.15): cube("Lane_Marker",(x,5,0.012),(0.045,42,0.018),lane,0.005)
    cube("World_Base",(0,5,-0.72),(18,46,0.35),ground,0.18)
    # Distinctive themed set dressing on both sides of the runner.
    for side in (-1,1):
        for j in range(7):
            y=-12+j*5.7
            x=side*(5.0+(j%2)*1.1)
            if idx in (0,6): # foliage / bamboo-like verticals
                cylinder("Environment_Trunk",(x,y,1.7),0.28,3.4,trim,8)
                for k in range(3):
                    ico("Canopy_Cluster",(x+side*(k-1)*0.65,y,3.1+(k%2)*0.45),(1.0,0.85,0.8),accent,1)
            elif idx in (1,2,8): # rocks / ice / crystals
                ob=ico("Faceted_Landmark",(x,y,1.0),(0.8+(j%3)*0.25,0.9,1.4+(j%2)),accent if idx==8 else trim,1)
                ob.rotation_euler[1]=0.15*(j%3)
            elif idx in (3,7,10): # industrial pylons
                cube("Industrial_Pylon",(x,y,1.4),(1.0,1.0,2.8),trim,0.12)
                cube("Accent_Panel",(x,y-0.53,1.55),(0.55,0.06,0.65),accent,0.025)
            else: # ruins, floating-rock-inspired plinths and banners
                cube("Stone_Pillar",(x,y,1.5),(1.1,1.1,3.0),trim,0.10)
                cube("Banner",(x,y,3.35),(0.75,0.12,0.8),accent,0.025)
    # World-specific entrance landmark
    cube("World_Gate_Left",(-3.65,18,2.3),(0.35,0.5,4.6),trim,0.05)
    cube("World_Gate_Right",(3.65,18,2.3),(0.35,0.5,4.6),trim,0.05)
    cube("World_Gate_Header",(0,18,4.55),(7.65,0.55,0.4),accent,0.05)
    setup_camera()
    scene=bpy.context.scene
    scene.render.filepath=os.path.join(PREVIEWS,slug+".png")
    bpy.ops.render.render(write_still=True)
    # Export only environment geometry; camera and lights remain in editable blend master.
    bpy.ops.object.select_all(action='DESELECT')
    for o in scene.objects:
        if o.type=='MESH': o.select_set(True)
    bpy.context.view_layer.objects.active=next(o for o in scene.objects if o.type=='MESH')
    glb=os.path.join(WORLDS,slug+".glb"); export_glb(glb)
    blend=os.path.join(WORLDS,slug+".blend"); bpy.ops.wm.save_as_mainfile(filepath=blend)
    manifest["worlds"].append({"id":slug,"label":label,"glb":os.path.relpath(glb,ROOT),"blend":os.path.relpath(blend,ROOT),"preview":os.path.relpath(scene.render.filepath,ROOT)})

# Shared gameplay props in their own GLB scenes
def prop_scene(name, builder):
    clear_scene(); builder()
    path=os.path.join(PROPS,name+".glb"); export_glb(path)
    manifest["props"].append({"id":name,"glb":os.path.relpath(path,ROOT)})
prop_scene("coin_gold",lambda: (cylinder("Coin_Gold",(0,0,0),0.55,0.12,mat("Gold",(0.98,0.62,0.08,1),0.75,0.24),32, (pi/2,0,0))))
prop_scene("barrier_orange",lambda: (cube("Barrier_Base",(0,0,0.45),(2.4,0.35,0.9),mat("Safety_Orange",(1,0.24,0.035,1)),0.12),cube("Barrier_Foot_L",(-0.85,0,0.05),(0.35,0.7,0.25),mat("Barrier_Dark",(0.12,0.13,0.15,1)),0.06),cube("Barrier_Foot_R",(0.85,0,0.05),(0.35,0.7,0.25),bpy.data.materials["Barrier_Dark"],0.06)))
prop_scene("crate_wood",lambda: cube("Crate_Wood",(0,0,0.55),(1.1,1.1,1.1),mat("Crate_Walnut",(0.34,0.16,0.065,1)),0.08))
prop_scene("magnet_red",lambda: (cylinder("Magnet_Left",(-0.34,0,0),0.18,0.8,mat("Magnet_Red",(0.85,0.06,0.08,1),0.25),16),cylinder("Magnet_Right",(0.34,0,0),0.18,0.8,bpy.data.materials["Magnet_Red"],16),cube("Magnet_Bridge",(0,0,0.42),(0.68,0.28,0.18),bpy.data.materials["Magnet_Red"],0.05)))
prop_scene("shield_blue",lambda: ico("Shield_Blue",(0,0,0),(0.65,0.18,0.8),mat("Shield_Blue_Mat",(0.08,0.45,0.95,1),0.45,0.25,0.2),2))

# Save a combined editable scene for convenient inspection.
clear_scene()
cube("Preview_Ground",(0,0,-0.2),(10,10,0.3),mat("Preview_Grey",(0.18,0.2,0.24,1)))
setup_camera()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ROOT,"EndlessRunner_AssetWorkbench.blend"))
with open(os.path.join(ROOT,"asset_manifest.json"),"w") as f: json.dump(manifest,f,indent=2)
print("ASSET_BUILD_COMPLETE",json.dumps({"worlds":len(manifest["worlds"]),"props":len(manifest["props"])}))
