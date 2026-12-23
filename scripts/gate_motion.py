"""A one-sided, motorised accordion gate for the Jinzhai Road entrance.

In gate coordinates the motor travels along +X when closing. Fixed-length
scissors pivot at the centre of each bay, their free ends sliding vertically in
the uprights. The kinematics are shared by the Blender scene and GLB writer.
Source images show the mechanism partly extended or parked, not its speed.
The interactive behaviour/speed and concealed hardware are illustrative.
"""
from math import acos, cos, sin, pi

BAYS = 17
EXTENDED = .665
PARKED = .116
LINK = 1.135
HINGE = .822
TRACK_X = -6.112
TRACK_Y = 1.23


def gate_pose(ob, frame, local=False):
    """Evaluate a pose directly, without relying on a dependency-graph update."""
    t = min(1., max(0., (frame-13)/72), max(0., (229-frame)/72))
    opened = t*t*(3-2*t)
    width = EXTENDED+(PARKED-EXTENDED)*opened
    pitch = ob['gateSense']*acos(width/LINK)
    along = width*ob['gateSlot']
    if local:
        x, y, z, yaw = TRACK_X, TRACK_Y, 0., 0.
    else:
        x, y, z, yaw = (ob[k] for k in ('gateX','gateY','gateZ','gateAzimuth'))
    return ((x+cos(yaw)*along, y+sin(yaw)*along, z+ob['gateHinge']),
            (0., pitch, yaw))


def boom_pitch(frame):
    u=min(1.,max(0.,(frame-13)/40),max(0.,(229-frame)/40))
    return -pi*.49*u*u*(3.-2.*u)

def animate_gates(scene, objects, local=False):
    """Editable closed, open, hold and closed cycle without handlers."""
    for boom in objects:
        if not boom.get('northBoom'):continue
        scene.frame_start=1
        scene.frame_end=241
        scene.render.fps=24
        boom.rotation_mode='XYZ'
        if local:
            boom.location=(-5.863,-.09,1.066)
            boom.rotation_euler.z=0.
        for frame in range(1,242,4):
            boom.rotation_euler.y=boom_pitch(frame)
            boom.keyframe_insert(data_path='rotation_euler',index=1,frame=frame,group='Boom')
        boom.animation_data.action.name='North gate · hinged barrier'
    scene.frame_set(1)
    moving = [o for o in objects if o.get('gateMover')]
    if not moving:
        return
    scene.render.fps=24
    scene.render.fps_base=1.
    scene.frame_start=1
    scene.frame_end=241
    for ob in moving:
        ob.rotation_mode='XYZ'
        for frame in (1,*range(13,86,4),*range(157,230,4),241):
            ob.location, ob.rotation_euler = gate_pose(ob, frame, local)
            ob.keyframe_insert(data_path='location',frame=frame,group='Track')
            if ob['gateSense']:
                ob.keyframe_insert(data_path='rotation_euler',index=1,frame=frame,group='Scissors')
        action=ob.animation_data.action
        action.name='West gate · '+ob.name.split('Door-')[-1]
        # Linear between samples and constant through the two dwell periods.
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        for kp in fc.keyframe_points:
                            kp.interpolation='LINEAR'
    scene.frame_set(1)
