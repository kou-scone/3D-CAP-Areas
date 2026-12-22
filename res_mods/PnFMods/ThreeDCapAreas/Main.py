# 3D CAP Areas v0.7.0 - LDR drawing; simple ownership colours.
API_VERSION = 'API_v1.0'
MOD_NAME = 'ThreeDCapAreas'
try:
    import events, utils, dataHub, constants, callbacks, ui
except:
    pass  # API objects are injected; ImportError is not exposed.
import SpatialUI
from Math import Matrix

CC = constants.UiComponents
WHITE = 0xFFFFFFFF
GREEN = 0xFF4CE8AA
RED = 0xFFFF3300
YELLOW = 0xFFFFCC33
LINE_WIDTH = 3
OPACITY = 0.3
SEA_HEIGHT = 0
HALF_PI = 1.5707963267948966
# LDR selected after visual comparison; keep scene depth testing enabled.
DRAW_STAGE = SpatialUI.LDR
DEPTH_TEST_BITS = SpatialUI.DT_BIT_ENABLE | SpatialUI.DT_BIT_INSIDE_BOX


def capColor(contested, relation):
    # Ownership, not invaderRelation/progress: a one-sided capture attempt
    # keeps the owner's colour until the game changes ownership.
    if contested:
        return YELLOW
    if relation in (constants.PlayerRelation.SELF, constants.PlayerRelation.ALLY):
        return GREEN
    if relation == constants.PlayerRelation.ENEMY:
        return RED
    return WHITE

def log(message):
    utils.logInfo('[' + MOD_NAME + '] ' + str(message))

class CapRings(object):
    def __init__(self):
        self.rings = {}
        self.states = {}
        self.timer = None
        self.last = None
        self.errorPhase = None
        self.phase = 'init'
        events.onBattleShown(self.start)
        events.onBattleQuit(self.stop)
        events.onBattleEnd(self.stop)
        log('loaded v0.7.0 simple bothInside yellow; draw pass=LDR')

    def start(self, *args):
        self.stop()
        self.timer = callbacks.perTick(self.update)
        log('battle shown; waiting for CAP geometry')

    def stop(self, *args):
        if self.timer is not None:
            callbacks.cancel(self.timer)
            self.timer = None
        for ring in self.rings.values():
            ring.visible = False
        self.rings.clear()
        self.states.clear()
        self.last = None
        self.errorPhase = None

    def update(self, *args):
        try:
            self.phase = 'time'
            now = utils.getTimeFromGameStart()
            if self.last is not None and 0 <= now - self.last < 0.2:
                return
            self.last = now
            self.phase = 'map scale'
            scale = ui.getLengthOnMiniMap(1.0)
            if scale <= 0:
                return
            # Convert normalized minimap coordinates to BigWorld units.
            # Centred-map origin and axis direction visually confirmed in v0.2.
            span = 1.0 / scale
            self.phase = 'CAP collection'
            caps = dataHub.getEntityCollections('capturePoint')
            seen = set()
            for entity in caps:
                self.phase = 'CAP components'
                cap = entity[CC.capturePoint]
                circle = entity[CC.circle]
                position = entity[CC.mapPosition].position
                key = cap.label
                if not cap.active or circle.radius <= 0:
                    continue
                self.phase = 'CAP coordinates'
                x = (position.x - 0.5) * span
                z = (0.5 - position.y) * span
                radius = circle.radius * span
                seen.add(key)
                if key not in self.rings:
                    self.phase = 'EllipseContour creation'
                    ring = SpatialUI.EllipseContour(1, DRAW_STAGE)
                    ring.visible = False
                    ring.lineWidth = LINE_WIDTH
                    ring.alphaFactor = OPACITY
                    params = SpatialUI.Params()
                    # Same scene occlusion flags as the existing 3D Hydro.
                    params.depthTestBits = DEPTH_TEST_BITS
                    SpatialUI.setParams(ring, params)
                    self.rings[key] = ring
                    log('created %s map=(%.6f,%.6f) world=(%.3f,%.3f) radius=%.3f span=%.3f' % (key, position.x, position.y, x, z, radius, span))
                ring = self.rings[key]
                self.phase = 'EllipseContour geometry'
                ring.set((0.0, 0.0, 0.0), radius * 2.0, radius * 2.0)
                matrix = Matrix()
                matrix.setPosRotateRPY((x, SEA_HEIGHT, z), (0.0, HALF_PI, 0.0))
                SpatialUI.setTransform(ring, matrix)
                self.phase = 'CAP ownership colour'
                relation = entity[CC.relation].value
                ring.color = capColor(cap.bothInside, relation)
                state = (relation, bool(cap.bothInside))
                if self.states.get(key) != state:
                    log('state %s relation=%s contested=%s colour=%s' % (key, relation, cap.bothInside, ring.color))
                    self.states[key] = state
                ring.visible = True
            for key in list(self.rings.keys()):
                if key not in seen:
                    self.rings[key].visible = False
                    del self.rings[key]
                    self.states.pop(key, None)
            if self.errorPhase is not None:
                log('drawing recovered')
                self.errorPhase = None
        except:
            for ring in self.rings.values():
                ring.visible = False
            if self.errorPhase != self.phase:
                log('drawing failed at: ' + self.phase)
                self.errorPhase = self.phase

capRings = CapRings()
