import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / 'assets'
W, H = 800, 450

def lerp(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def vgrad(top, bottom):
    im = Image.new('RGB', (W, H))
    px = im.load()
    for y in range(H):
        t = y / (H - 1)
        c = lerp(top, bottom, t)
        for x in range(W):
            px[x, y] = c
    return im

def make_stars(seed, n=220, max_r=2.0):
    rnd = random.Random(seed)
    return [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.4, max_r),
             rnd.uniform(0.15, 1.0), rnd.uniform(0, 2*math.pi)) for _ in range(n)]

def draw_stars(draw, stars, t, speed=0.6, dim=1.0):
    for x, y, r, bright, ph in stars:
        xx = (x + t * speed * (0.4 + r)) % W
        tw = 0.65 + 0.35 * math.sin(t * 2.0 + ph)
        v = int(255 * bright * tw * dim)
        if r > 1.35:
            draw.ellipse([xx-r, y-r, xx+r, y+r], fill=(v, v, min(255, int(v*1.05))))
            if r > 1.8:
                draw.line([xx-r*2.4, y, xx+r*2.4, y], fill=(v//4, v//4, v//3), width=1)
                draw.line([xx, y-r*2.4, xx, y+r*2.4], fill=(v//4, v//4, v//3), width=1)
        else:
            draw.point((int(xx), int(y)), fill=(v, v, min(255, int(v*1.1))))

def planet_layer(cx, cy, R, light=(255, 190, 120), dark=(25, 12, 30),
                 atmo=(90, 140, 255), ring=None, ring_tilt=0.28, t=0.0, stripe=True):
    """Pre-render one sphere-on-transparent layer with 3D terminator shading."""
    size = int(R * 5)
    layer = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ox, oy = size//2, size//2
    # atmospheric glow
    for i in range(18, 0, -1):
        rr = R + i * 2.2
        alpha = int(55 * (1 - i/19) ** 2)
        d.ellipse([ox-rr, oy-rr, ox+rr, oy+rr], fill=(*atmo, alpha))
    # sphere: scanline shading from a light direction (top-left)
    lx, ly = -0.52, -0.58
    for yy in range(int(cy - R), int(cy + R) + 1):
        dyy = (yy - cy) / R
        if abs(dyy) > 1: continue
        half = math.sqrt(max(0, 1 - dyy*dyy)) * R
        x0, x1 = int(cx - half), int(cx + half)
        for xx in range(x0, x1 + 1, 2):
            dx = (xx - cx) / R
            z = math.sqrt(max(0, 1 - dx*dx - dyy*dyy))
            # fake normal
            nx, ny, nz = dx, dyy, z
            shade = max(0.0, nx*lx + ny*ly + nz*0.62)
            # bands
            band = 0.0
            if stripe:
                band = 0.08 * math.sin((dyy + 0.12*math.sin(t*0.3)) * 16)
            c = lerp(dark, light, min(1.0, shade*1.15 + band))
            # rim light
            rim = (1 - z) ** 3 * 0.35
            c = (min(255, int(c[0]+rim*atmo[0])), min(255, int(c[1]+rim*atmo[1])), min(255, int(c[2]+rim*atmo[2])))
            d.line([(xx, yy), (xx+1, yy)], fill=(*c, 255))
    # clip sphere into circle by masking outside (scanlines already inside, glow outside)
    mask = Image.new('L', (size, size), 0)
    md = ImageDraw.Draw(mask)
    # keep glow + sphere: just leave as is (glow was drawn before sphere, sphere inside)
    # rings
    if ring:
        front = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        fd = ImageDraw.Draw(front)
        rx = R * 1.8
        ry = rx * ring_tilt
        for wdt, alpha in [(int(R*0.24), 60), (int(R*0.16), 130), (int(R*0.08), 210)]:
            fd.ellipse([ox-rx, oy-ry, ox+rx, oy+ry], outline=(*ring, alpha), width=max(1, wdt))
        # mask lower half for front ring / upper behind handled by draw order in caller
        layer = Image.alpha_composite(layer, front)
    return layer

def add_film(img, scanlines=False, vignette=True):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if scanlines:
        for y in range(0, H, 3):
            d.line([(0, y), (W, y)], fill=(0, 0, 0, 28))
    if vignette:
        for i in range(60):
            a = int(80 * (i/60)**2)
            d.rectangle([i, i, W-1-i, H-1-i], outline=(0, 0, 0, a), width=1)
    return Image.alpha_composite(img.convert('RGBA'), ov)

def save_gif(frames, name, duration=80, colors=128):
    # global adaptive palette from first + middle frame combination for better coherence
    base = frames[len(frames)//2].convert('RGB')
    pal = base.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
    qframes = [f.convert('RGB').quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) for f in frames]
    path = OUT / name
    qframes[0].save(path, save_all=True, append_images=qframes[1:], duration=duration, loop=0, optimize=True, disposal=2)
    print(name, path.stat().st_size, len(frames))

def shot1():
    name = 'space-rings-3d.gif'
    stars_far = make_stars(11, 260, 1.4)
    stars_near = make_stars(12, 80, 2.2)
    # pre-render planet and ring layers (ring behind/front separately)
    R = 118
    cx, cy = 505, 225
    light = (255, 205, 140)
    dark = (18, 10, 40)
    ring_col = (255, 170, 95)
    frames = []
    N = 32
    for f in range(N):
        t = f / N
        img = vgrad((7, 5, 28), (2, 1, 10)).convert('RGBA')
        # nebula glow blobs
        neb = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        nd = ImageDraw.Draw(neb)
        for k, (nx, ny, col) in enumerate([(140, 120, (70, 35, 150)), (670, 95, (25, 70, 160)), (300, 390, (140, 50, 95))]):
            r = 150 + 25*math.sin(t*2*math.pi + k)
            nd.ellipse([nx-r, ny-r*0.7, nx+r, ny+r*0.7], fill=(*col, 55))
        neb = neb.filter(ImageFilter.GaussianBlur(55))
        img = Image.alpha_composite(img, neb)
        d = ImageDraw.Draw(img)
        draw_stars(d, stars_far, t, speed=0.22)
        # distant tiny planet top-left
        d.ellipse([92, 72, 152, 132], fill=(34, 62, 110))
        d.ellipse([99, 74, 153, 124], fill=(66, 112, 180))
        # planet back ring halo
        ring = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        rd = ImageDraw.Draw(ring)
        rx, ry = R*2.05, R*2.05*0.27
        for wdt, alpha, col in [(30, 45, (255,130,60)), (18, 120, (255,175,110)), (7, 230, (255,225,180))]:
            rd.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], outline=(*col, alpha), width=wdt)
        ring = ring.filter(ImageFilter.GaussianBlur(1.2))
        # draw back half clipped to top half
        back = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        back.paste(ring.crop((0, 0, W, cy)), (0, 0))
        img = Image.alpha_composite(img, back)
        # planet body (render at 1x, placed by absolute coords)
        pl = planet_layer(cx, cy, R, light=light, dark=dark, atmo=(100, 150, 255), t=t)
        size = pl.size[0]
        img.alpha_composite(pl, (int(cx-size/2), int(cy-size/2)))
        # front ring over lower half
        front = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        front.paste(ring.crop((0, cy, W, H)), (0, cy))
        # erase ring where it would cross planet interior? draw front arc over planet bottom with partial alpha is fine
        img = Image.alpha_composite(img, front)
        # small moon orbiting
        ang = t * 2 * math.pi
        mx = cx + 255 * math.cos(ang)
        my = cy + 70 * math.sin(ang)
        for rr, c in [(11, (180,190,220)), (8, (225,232,255)), (5, (255,255,255))]:
            d.ellipse([mx-rr, my-rr, mx+rr, my+rr], fill=c)
        draw_stars(d, stars_near, t, speed=1.4, dim=0.9)
        # comet streak
        cx0 = (t * 900) % (W + 250) - 100
        cy0 = 70 + (t * 900) % (W + 250) * 0.16
        d.line([(cx0, cy0), (cx0+85, cy0-14)], fill=(120, 190, 255, 110), width=2)
        img = add_film(img, vignette=True)
        frames.append(img)
    save_gif(frames, name, duration=85)

def shot2():
    name = 'rust-orbital-3d.gif'
    stars = make_stars(21, 220, 1.8)
    frames = []
    N = 32
    # wireframe station vertices
    def rot_y(p, a):
        x, y, z = p
        return (x*math.cos(a) + z*math.sin(a), y, -x*math.sin(a) + z*math.cos(a))
    def proj(p, ox, oy, scale=1.0):
        x, y, z = p
        k = 420 / (420 + z)
        return (ox + x*k*scale, oy + y*k*scale)
    # build station edges: central octahedron + solar panels + ring
    verts = [(1,0,0),(-1,0,0),(0,1.4,0),(0,-1.4,0),(0,0,1),(0,0,-1)]
    edges = [(0,2),(2,1),(1,3),(3,0),(0,4),(4,1),(1,5),(5,0),(2,4),(4,3),(3,5),(5,2)]
    frames = []
    for f in range(N):
        t = f / N
        img = vgrad((14, 5, 3), (3, 1, 1)).convert('RGBA')
        neb = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        nd = ImageDraw.Draw(neb)
        nd.ellipse([-80, 210, 500, 620], fill=(150, 45, 10, 85))
        nd.ellipse([520, -80, 930, 260], fill=(80, 22, 8, 80))
        neb = neb.filter(ImageFilter.GaussianBlur(60))
        img = Image.alpha_composite(img, neb)
        d = ImageDraw.Draw(img)
        draw_stars(d, stars, t, speed=0.35)
        # distant rusty planet limb bottom-right
        d.ellipse([610, 300, 980, 640], fill=(28, 12, 8))
        d.ellipse([632, 305, 985, 630], fill=(95, 42, 18))
        d.ellipse([650, 308, 1000, 600], fill=(155, 67, 24))
        # orbital arc
        d.arc([470, 195, 860, 520], 190, 340, fill=(255, 150, 70, 160), width=2)
        ang = t * 2 * math.pi * 2
        sx, sy = 360, 205
        # station silhouette glow
        glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        # solar panels left/right (3D parallelogram)
        for side in (-1, 1):
            p1 = (side*0.9, -0.55, 0)
            p2 = (side*2.5, -0.8, 0.15)
            p3 = (side*2.5, 0.5, 0.15)
            p4 = (side*0.9, 0.45, 0)
            pts = [proj(rot_y(p, ang), sx, sy, 92) for p in (p1,p2,p3,p4)]
            fill = (38+int(12*math.sin(t*6)), 55, 72) if side < 0 else (48, 68, 86)
            d.polygon(pts, fill=(*fill, 255), outline=(255, 125, 55, 255))
            # grid lines
            for i in range(1, 4):
                u = i / 4
                a = (pts[0][0] + (pts[1][0]-pts[0][0])*u, pts[0][1] + (pts[1][1]-pts[0][1])*u)
                b = (pts[3][0] + (pts[2][0]-pts[3][0])*u, pts[3][1] + (pts[2][1]-pts[3][1])*u)
                d.line([a, b], fill=(255, 150, 80, 120), width=1)
        # struts
        for side in (-1, 1):
            a = proj(rot_y((side*0.9, 0, 0), ang), sx, sy, 92)
            b = proj(rot_y((side*2.5, 0, 0.1), ang), sx, sy, 92)
            d.line([a, b], fill=(230, 115, 55, 255), width=4)
        # rotating gear ring around core (Rust-inspired)
        for k in range(10):
            a0 = ang + k * 2*math.pi/10
            p = (math.cos(a0)*1.15, math.sin(a0)*1.15, 0.2*math.sin(a0*2))
            q = (math.cos(a0)*1.42, math.sin(a0)*1.42, 0.0)
            d.line([proj(rot_y(p, ang), sx, sy, 92), proj(rot_y(q, ang), sx, sy, 92)], fill=(255, 140, 60, 255), width=6)
        # core octahedron edges
        for a, b in edges:
            pa = proj(rot_y(verts[a], ang), sx, sy, 92)
            pb = proj(rot_y(verts[b], ang), sx, sy, 92)
            d.line([pa, pb], fill=(255, 190, 120, 255), width=3)
        core = proj(rot_y((0,0,0), ang), sx, sy, 92)
        d.ellipse([core[0]-30, core[1]-30, core[0]+30, core[1]+30], fill=(120, 42, 16, 230), outline=(255, 205, 145, 255), width=2)
        # engine flame
        fl = 16 + 6*math.sin(t*24)
        ex = sx - 128
        d.polygon([(ex, sy-10), (ex-fl*2.2, sy), (ex, sy+10)], fill=(255, 150, 50, 200))
        d.polygon([(ex, sy-5), (ex-fl*1.5, sy), (ex, sy+5)], fill=(255, 235, 170, 230))
        # small cargo ship orbit
        ox, oy = 360 + 250*math.cos(ang*0.5), 205 + 55*math.sin(ang*0.5)
        d.polygon([(ox+14, oy), (ox-8, oy-5), (ox-8, oy+5)], fill=(255, 160, 80, 255))
        d.line([(ox-8, oy), (ox-28, oy)], fill=(255, 100, 40, 220), width=3)
        # HUD corners & text
        cyan = (255, 145, 65)
        for (x0,y0,sx_,sy_) in [(24,24,1,1),(W-24,24,-1,1),(24,H-24,1,-1),(W-24,H-24,-1,-1)]:
            d.line([(x0, y0), (x0+48*sx_, y0)], fill=cyan, width=2)
            d.line([(x0, y0), (x0, y0+30*sy_)], fill=cyan, width=2)
        d.text((36, 34), "RUST // ORBITAL", fill=(255, 185, 110))
        d.text((36, 50), "CARGO STATION 09  ·  FERROUS OXIDE DRIVE", fill=(190, 100, 55))
        d.text((W-205, H-40), f"T+{f:02d}  SYNC 98.4%", fill=(210, 120, 65))
        img = add_film(img, scanlines=True, vignette=True)
        frames.append(img)
    save_gif(frames, name, duration=90)

def shot3():
    name = 'space-shooter-game.gif'
    stars = make_stars(31, 200, 1.6)
    rnd = random.Random(7)
    asteroids = [(rnd.uniform(0, W), rnd.uniform(-H, H), rnd.uniform(14, 38),
                  rnd.uniform(0.4, 1.0), rnd.uniform(0, 2*math.pi), rnd.randint(5, 8)) for _ in range(9)]
    frames = []
    N = 36
    for f in range(N):
        t = f / N
        img = vgrad((4, 8, 24), (1, 2, 9)).convert('RGBA')
        # nebula
        neb = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        nd = ImageDraw.Draw(neb)
        nd.ellipse([430, 30, 820, 330], fill=(30, 55, 120, 80))
        nd.ellipse([-120, 210, 250, 550], fill=(120, 36, 55, 70))
        neb = neb.filter(ImageFilter.GaussianBlur(55))
        img = Image.alpha_composite(img, neb)
        d = ImageDraw.Draw(img)
        draw_stars(d, stars, t*3, speed=1.5)
        # speed streaks
        for k in range(14):
            y = (k*37 + f*18) % H
            x = (k*97) % W
            d.line([(x, y), (x-3, y+18)], fill=(90, 140, 200, 80), width=1)
        # asteroids scrolling downward, rotating polygon
        for ax, ay, r, spd, ph, sides in asteroids:
            yy = (ay + f*spd*9) % (H + 120) - 60
            xx = (ax + 14*math.sin(t*6 + ph)) % W
            pts = []
            for i in range(sides):
                a = ph + f*0.05 + i * 2*math.pi/sides
                rr = r * (0.75 + 0.25*math.sin(i*2.7 + ph))
                pts.append((xx + rr*math.cos(a), yy + rr*math.sin(a)))
            d.polygon(pts, fill=(58, 50, 72), outline=(145, 110, 105))
            d.line([pts[0], pts[1]], fill=(220, 170, 120), width=2)
        # enemy ships descending top right
        for k in range(2):
            ex = 555 + 120*k + 30*math.sin(t*2*math.pi + k)
            ey = 84 + 40*k + 12*math.sin(t*4*math.pi + k)
            d.polygon([(ex, ey+18), (ex-20, ey-10), (ex-6, ey-4), (ex+6, ey-4), (ex+20, ey-10)], fill=(170, 55, 45), outline=(255, 170, 130))
            d.ellipse([ex-5, ey-5, ex+5, ey+5], fill=(255, 150, 80))
        # player ship (3D-ish angled) at bottom-left
        px, py = 190, 330 + 4*math.sin(t*4*math.pi)
        # engine glow
        d.ellipse([px-38, py+12, px+30, py+30], fill=(30, 90, 150, 90))
        d.polygon([(px-44, py+18), (px-22, py+10), (px-22, py+24)], fill=(255, 130, 45))
        d.polygon([(px-40, py+16), (px-25, py+12), (px-25, py+22)], fill=(255, 235, 170))
        body = [(px+48, py), (px+5, py-13), (px-28, py-9), (px-36, py+8), (px+8, py+15)]
        d.polygon(body, fill=(42, 68, 98), outline=(160, 220, 255))
        d.polygon([(px+30, py-3), (px-8, py-9), (px-8, py+8), (px+30, py+5)], fill=(70, 112, 150))
        d.ellipse([px+13, py-5, px+27, py+5], fill=(90, 200, 255), outline=(210, 250, 255))
        # lasers firing on cycle
        phase = (f % 12) / 12
        for k in range(3):
            lx = px + 48 + phase*300 + k*80
            if lx < W:
                d.line([(lx, py-2 - k*8), (lx+55, py-2 - k*8)], fill=(255, 150, 60, 230), width=3)
                d.line([(lx+55, py-2-k*8), (lx+85, py-2-k*8)], fill=(255, 245, 210, 180), width=1)
        # small hit spark on asteroid at frame range
        if 8 <= f <= 20:
            hx = 590 + (f-8)*3
            hy = 170 + (f-8)*4
            d.ellipse([hx-10, hy-10, hx+10, hy+10], fill=(255, 200, 110, 160))
            d.ellipse([hx-4, hy-4, hx+4, hy+4], fill=(255, 255, 230))
        # HUD
        cyan = (100, 220, 255)
        orange = (255, 150, 65)
        d.rectangle([0, 0, W-1, 34], fill=(4, 8, 18, 190))
        d.line([(0, 34), (W, 34)], fill=(60, 130, 180), width=1)
        d.text((18, 11), "SCORE 00480", fill=cyan)
        d.text((145, 11), "SHIELD 87%", fill=orange)
        d.text((270, 11), "WAVE 03", fill=(200, 230, 255))
        d.text((W-150, 11), "RUST EDITION", fill=orange)
        # hud health bar
        d.rectangle([555, 14, 625, 22], outline=cyan)
        d.rectangle([557, 16, 557+int(66*0.87), 20], fill=cyan)
        # bottom vignette
        d.rectangle([0, H-22, W, H], fill=(2, 4, 10, 200))
        d.text((18, H-17), "ARROW KEYS / SPACE TO FIRE", fill=(120, 170, 200))
        img = add_film(img, scanlines=True, vignette=True)
        frames.append(img)
    save_gif(frames, name, duration=75)

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    shot1(); shot2(); shot3()
