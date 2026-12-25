"""Reusable smoke and explosions for Ursina.   Needs: pip install ursina pillow

Import it AFTER you create the app:   app = Ursina()

    from smoke_gen import Smoke, burst, plume, trail, explosion
    smoke = Smoke()               # call smoke.update(dt) every frame
    burst(smoke, x, y)            # instant ring of dense puffs
    plume(smoke, x, y, dt)        # call every frame for a steady stream
    trail(smoke, x, y, dt)        # thinner smoke for something moving
    explosion(smoke, x, y)        # flash + fireball + sparks + shockwave + smoke

Each smoke puff starts almost black, turns grey as it ages, swells, swirls and fades.
"""
from ursina import *
from panda3d.core import TransparencyAttrib
from PIL import Image
import math, random, time

rnd = random.random


def soft_circle_texture(size=64):
    """White circle fading to transparent at the edge (built in code, no image files)."""
    img = Image.new('RGBA', (size, size))
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            d = min(1, math.hypot(x - c, y - c) / c)
            img.putpixel((x, y), (255, 255, 255, int(255 * (1 - d) ** 1.2)))
    return Texture(img)


# per-kind settings: drag per second (lower = slows faster), and depth (lower = closer to camera)
DRAG  = {'smoke': .2, 'fire': .1, 'spark': .5, 'wave': .05}
DEPTH = {'smoke': 1.0, 'fire': .6, 'spark': .3, 'wave': .8}


def puff_color(p, u):
    """Colour of a puff at life fraction u (0 = just born, 1 = gone)."""
    if p.kind == 'fire':                       # white-yellow -> orange -> dark red
        if u < .4:
            t = u / .4
            return color.rgba(1, .95 - .45 * t, .6 - .5 * t, (1 - u) ** 1.2 * .9)
        t = (u - .4) / .6
        return color.rgba(1 - .7 * t, .5 - .4 * t, .1 - .05 * t, (1 - u) ** 1.2 * .9)
    if p.kind == 'spark':                      # bright yellow -> orange
        return color.rgba(1, .8 - .4 * u, .3 - .2 * u, (1 - u) ** .7)
    if p.kind == 'wave':                       # faint pale ring
        return color.rgba(.9, .9, .85, (1 - u) ** 2 * .35)
    if p.hot and p.age < .5:                   # smoke that glows orange-brown at first
        h = p.age / .5
        return color.rgba(1 - .85 * h, .75 - .65 * h, .35 - .25 * h, .7)
    g = .05 + .38 * u                          # black -> dark grey, fading out
    return color.rgba(g, g, g + .01, (1 - u) ** 1.2 * .6)


class Smoke:
    """Recycled pool of soft circles. Used for smoke, fire, sparks and shockwaves."""
    def __init__(self, n=1500):
        tex = soft_circle_texture()
        self.pool = []
        for _ in range(n):
            e = Entity(model='quad', texture=tex, enabled=False)
            e.set_transparency(TransparencyAttrib.M_alpha)
            e.set_depth_write(False)
            self.pool.append(e)

    def puff(self, x, y, speed, r, grow, life, hot=False, ang=None, kind='smoke', z=0):
        """One particle. ang in radians (None = random). kind: 'smoke', 'fire', 'spark' or 'wave'.
        z shifts it in depth (lower = closer to the camera)."""
        p = next((e for e in self.pool if not e.enabled), None)
        if p is None:
            return
        if ang is None:
            ang = rnd() * math.tau
        p.position = Vec3(x, y, DEPTH[kind] + rnd() * .3 + z)
        p.vx, p.vy = math.cos(ang) * speed, math.sin(ang) * speed
        p.age, p.life, p.r, p.grow = 0, life, r, grow
        p.hot, p.kind, p.seed = hot, kind, rnd() * 6
        p.enabled = True

    def update(self, dt):
        now = time.time()
        for p in self.pool:
            if not p.enabled:
                continue
            p.age += dt
            if p.age >= p.life:
                p.enabled = False
                continue
            u = p.age / p.life
            d = DRAG[p.kind] ** dt                                                # drag: bursts slow down and hang
            p.vx = p.vx * d + math.sin(p.y * .9 + p.seed + now * 2) * 2.5 * dt   # gentle swirl
            p.vy = p.vy * d + math.cos(p.x * .9 + p.seed) * 2.5 * dt
            p.x += p.vx * dt
            p.y += p.vy * dt
            p.r += p.grow * dt                                                    # puffs swell as they age
            p.scale = max(p.r, 0) * 2
            p.color = puff_color(p, u)

    def clear(self):
        for p in self.pool:
            p.enabled = False


def pick(v):
    """(min, max) -> random value in range; a single number stays as is."""
    lo, hi = v if isinstance(v, (tuple, list)) else (v, v)
    return lo + rnd() * (hi - lo)


# ---------------- the ways smoke comes out ----------------
def burst(smoke, x, y, amount=1.0, count=110, hot=40,
          speed=(4, 13), size=(.5, 1.0), grow=(1.5, 2.7), life=(3, 5.5),
          direction=0, spread=360, z=0):
    """Instant burst of dense puffs. Every option has a default, so burst(smoke, x, y) just works.

    amount     multiplies count (quick way to make it bigger or smaller)
    count      number of puffs
    hot        how many of the puffs glow orange-brown at first
    speed, size, grow, life   (min, max) ranges, or a single number
    direction  angle in degrees the burst points at (0 = right, 90 = up)
    spread     cone width in degrees (360 = full ring, 40 = narrow jet)
    z          depth offset (lower = closer to the camera)
    """
    for i in range(int(count * amount)):
        ang = math.radians(direction + (rnd() - .5) * spread)
        smoke.puff(x, y, pick(speed), pick(size), pick(grow), pick(life), hot=i < hot, ang=ang, z=z)


def plume(smoke, x, y, dt, amount=1.0, z=0):
    """Steady stream of slower puffs. Call every frame."""
    for _ in range(int(110 * amount * dt + rnd())):
        smoke.puff(x + rnd() - .5, y + rnd() - .5, 1 + rnd() * 5, .45 + rnd() * .45,
                   1.2 + rnd() * 1.2, 2.5 + rnd() * 2.5, hot=rnd() < .2, z=z)


def trail(smoke, x, y, dt, amount=1.0, z=0):
    """Thinner smoke behind something moving. Call every frame at its tail."""
    for _ in range(int(100 * amount * dt + rnd())):
        smoke.puff(x + (rnd() - .5) * .3, y, .5 + rnd() * 1.8, .45 + rnd() * .35,
                   1.0, 2 + rnd() * 1.5, z=z)


def explosion(smoke, x, y, size=1.0, fire=70, sparks=50, smoke_amount=1.0, shockwave=True, z=0):
    """A full explosion: white flash, rolling fireball, flying sparks, shockwave ring, lingering smoke.

    size           scales everything (radius and speeds); 1.0 is a medium blast
    fire           number of fireball puffs (0 = no fire)
    sparks         number of flying sparks (0 = none)
    smoke_amount   multiplies the amount of smoke left behind (0 = none)
    shockwave      True/False for the expanding ring
    z              depth offset for the whole explosion (lower = closer to the camera)
    """
    s = size
    # 1. flash: one big bright blob that vanishes almost instantly
    smoke.puff(x, y, 0, 1.5 * s, 14 * s, .18, kind='fire', z=z)
    # 2. fireball: hot puffs that billow outward and cool to red
    for _ in range(fire):
        smoke.puff(x, y, pick((1, 8)) * s, pick((.5, 1.0)) * s, pick((.8, 2.0)) * s,
                   pick((.5, 1.1)), kind='fire', z=z)
    # 3. sparks: tiny fast bright specks
    for _ in range(sparks):
        smoke.puff(x, y, pick((8, 22)) * s, pick((.06, .14)) * s, 0, pick((.4, 1.2)), kind='spark', z=z)
    # 4. shockwave: thin ring of pale puffs racing outward
    if shockwave:
        for i in range(48):
            smoke.puff(x, y, 18 * s, .35 * s, 1.5 * s, .35, ang=i / 48 * math.tau, kind='wave', z=z)
    # 5. smoke: dark cloud that lingers after the fire is gone
    burst(smoke, x, y, amount=smoke_amount * s, count=70, hot=0,
          speed=(1, 7 * s), size=(.7, 1.3), grow=(1.5, 2.5), life=(3.5, 6.5), z=z)