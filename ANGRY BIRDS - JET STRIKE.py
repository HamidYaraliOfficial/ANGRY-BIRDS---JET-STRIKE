import sys, math, random
from enum import Enum, auto
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PyQt6.QtCore    import Qt, QTimer, QRect, QPointF
from PyQt6.QtGui     import (QPainter, QColor, QBrush, QPen, QFont,
                              QLinearGradient, QRadialGradient, QPolygon)
from PyQt6.QtCore    import QPoint
from PyQt6.QtWidgets import (
    QApplication, QWidget, QMainWindow,
    QVBoxLayout, QHBoxLayout, QLabel
)
from PyQt6.QtCore import (
    Qt, QTimer, QRect, QPoint, QPointF,
    QRectF, QLineF, pyqtSignal
)
from PyQt6.QtGui import (
    QPainter, QColor, QBrush, QPen, QFont,
    QLinearGradient, QRadialGradient,
    QPolygonF, QPainterPath, QKeyEvent,
    QMouseEvent, QPalette
)


# ═══════════════════════════════════════════════════════════════
#  ENUMS
# ═══════════════════════════════════════════════════════════════
class GameState(Enum):
    MENU       = auto()
    PLAYING    = auto()
    PAUSED     = auto()
    GAME_OVER  = auto()
    LEVEL_DONE = auto()

class Theme(Enum):
    DAY    = auto()
    NIGHT  = auto()
    DESERT = auto()
    ARCTIC = auto()

class Language(Enum):
    EN = auto()
    FA = auto()

class JetType(Enum):
    F16    = auto()
    F22    = auto()
    A10    = auto()
    B2     = auto()
    SU27   = auto()
    SU34   = auto()
    MIG29  = auto()
    J20    = auto()
    J10    = auto()
    TU160  = auto()

class BombType(Enum):
    STANDARD  = auto()
    HEAVY     = auto()
    CLUSTER   = auto()
    NAPALM    = auto()
    BUNKER    = auto()
    THERMOBAR = auto()
    EMP       = auto()
    GUIDED    = auto()
    VACUUM    = auto()
    HYPERSONIC= auto()
    NUCLEAR    = auto()

# ═══════════════════════════════════════════════════════════════
#  JET DEFINITIONS
# ═══════════════════════════════════════════════════════════════
JETS = {
    JetType.F16: {
        "name":"F-16 Falcon","speed":6,"bomb_slots":4,
        "unlock_level":1,"color":QColor(100,140,200),
        "origin":"🇺🇸","desc":"Fast multi-role fighter",
        "nation":"USA"
    },
    JetType.F22: {
        "name":"F-22 Raptor","speed":7,"bomb_slots":5,
        "unlock_level":2,"color":QColor(80,120,180),
        "origin":"🇺🇸","desc":"Stealth air superiority",
        "nation":"USA"
    },
    JetType.A10: {
        "name":"A-10 Warthog","speed":4,"bomb_slots":8,
        "unlock_level":3,"color":QColor(80,100,70),
        "origin":"🇺🇸","desc":"Heavy ground attack",
        "nation":"USA"
    },
    JetType.B2: {
        "name":"B-2 Spirit","speed":5,"bomb_slots":10,
        "unlock_level":4,"color":QColor(40,40,50),
        "origin":"🇺🇸","desc":"Stealth strategic bomber",
        "nation":"USA"
    },
    JetType.SU27: {
        "name":"Su-27 Flanker","speed":7,"bomb_slots":5,
        "unlock_level":2,"color":QColor(100,120,160),
        "origin":"🇷🇺","desc":"Air superiority fighter",
        "nation":"RUS"
    },
    JetType.SU34: {
        "name":"Su-34 Fullback","speed":6,"bomb_slots":9,
        "unlock_level":3,"color":QColor(90,110,80),
        "origin":"🇷🇺","desc":"Supersonic strike bomber",
        "nation":"RUS"
    },
    JetType.MIG29: {
        "name":"MiG-29 Fulcrum","speed":8,"bomb_slots":4,
        "unlock_level":1,"color":QColor(120,130,150),
        "origin":"🇷🇺","desc":"Agile frontline fighter",
        "nation":"RUS"
    },
    JetType.J20: {
        "name":"J-20 Mighty Dragon","speed":7,"bomb_slots":6,
        "unlock_level":4,"color":QColor(60,80,120),
        "origin":"🇨🇳","desc":"5th gen stealth fighter",
        "nation":"CHN"
    },
    JetType.J10: {
        "name":"J-10 Vigorous Dragon","speed":6,"bomb_slots":5,
        "unlock_level":2,"color":QColor(80,100,140),
        "origin":"🇨🇳","desc":"Multi-role delta wing",
        "nation":"CHN"
    },
    JetType.TU160: {
        "name":"Tu-160 Blackjack","speed":5,"bomb_slots":12,
        "unlock_level":5,"color":QColor(50,55,65),
        "origin":"🇷🇺","desc":"Strategic supersonic bomber",
        "nation":"RUS"
    },
}

# ═══════════════════════════════════════════════════════════════
#  BOMB DEFINITIONS
# ═══════════════════════════════════════════════════════════════
BOMB_PROPS = {
    BombType.STANDARD: {
        "name":"Standard","damage":30,"radius":35,"speed":5,
        "count":20,   # افزایش از 8 به 20
        "color":QColor(60,60,60),"blast_color":QColor(255,180,50),
        "desc":"General purpose","unlock_level":1
    },
    BombType.HEAVY: {
        "name":"Heavy Bomb","damage":75,"radius":60,"speed":4,
        "count":12,   # افزایش از 4 به 12
        "color":QColor(80,50,30),"blast_color":QColor(255,120,30),
        "desc":"High explosive","unlock_level":1
    },
    BombType.CLUSTER: {
        "name":"Cluster","damage":20,"radius":25,"speed":5,
        "count":15,   # افزایش از 6 به 15
        "color":QColor(100,80,30),"blast_color":QColor(220,160,40),
        "desc":"Area denial","unlock_level":2
    },
    BombType.NAPALM: {
        "name":"Napalm","damage":50,"radius":55,"speed":4,
        "count":12,   # افزایش از 5 به 12
        "color":QColor(180,60,10),"blast_color":QColor(255,80,10),
        "desc":"Incendiary","unlock_level":2
    },
    BombType.BUNKER: {
        "name":"Bunker Buster","damage":120,"radius":45,"speed":6,
        "count":8,    # افزایش از 2 به 8
        "color":QColor(50,50,80),"blast_color":QColor(200,200,255),
        "desc":"Penetrates armor","unlock_level":3
    },
    BombType.THERMOBAR: {
        "name":"Thermobaric","damage":100,"radius":80,"speed":4,
        "count":8,    # افزایش از 3 به 8
        "color":QColor(150,30,30),"blast_color":QColor(255,60,20),
        "desc":"Vacuum explosion","unlock_level":3
    },
    BombType.EMP: {
        "name":"EMP Bomb","damage":40,"radius":100,"speed":5,
        "count":8,    # افزایش از 3 به 8
        "color":QColor(30,120,180),"blast_color":QColor(100,200,255),
        "desc":"Wide area disable","unlock_level":3
    },
    BombType.GUIDED: {
        "name":"Guided Missile","damage":90,"radius":40,"speed":8,
        "count":10,   # افزایش از 4 به 10
        "color":QColor(60,120,60),"blast_color":QColor(150,255,100),
        "desc":"Precision strike","unlock_level":4
    },
    BombType.VACUUM: {
        "name":"Vacuum Bomb","damage":150,"radius":90,"speed":3,
        "count":6,    # افزایش از 2 به 6
        "color":QColor(100,20,20),"blast_color":QColor(255,30,10),
        "desc":"Massive destruction","unlock_level":5
    },
    BombType.HYPERSONIC: {
        "name":"Hypersonic","damage":200,"radius":70,"speed":12,
        "count":5,    # افزایش از 1 به 5
        "color":QColor(40,40,120),"blast_color":QColor(80,120,255),
        "desc":"Unstoppable speed","unlock_level":5
    },
        BombType.NUCLEAR: {
        "name":        "Nuclear Bomb",
        "damage":      999,
        "radius":      220,
        "speed":       3,
        "count":       1,
        "color":       QColor(20, 180, 20),
        "blast_color": QColor(255, 255, 80),
        "desc":        "Destroys everything in range",
        "unlock_level": 6,
    },

}


# ═══════════════════════════════════════════════════════════════
#  TRANSLATIONS
# ═══════════════════════════════════════════════════════════════
TR = {
    "play":         {"EN":"Play",           "FA":"بازی"},
    "settings":     {"EN":"Settings",       "FA":"تنظیمات"},
    "quit":         {"EN":"Quit",           "FA":"خروج"},
    "pause":        {"EN":"Paused",         "FA":"توقف"},
    "resume":       {"EN":"Resume",         "FA":"ادامه"},
    "restart":      {"EN":"Restart",        "FA":"شروع مجدد"},
    "menu":         {"EN":"Main Menu",      "FA":"منو"},
    "next":         {"EN":"Next Level",     "FA":"مرحله بعد"},
    "game_over":    {"EN":"Game Over",      "FA":"پایان بازی"},
    "level_complete":{"EN":"Level Complete","FA":"مرحله تمام شد"},
    "score":        {"EN":"Score",          "FA":"امتیاز"},
    "level":        {"EN":"Level",          "FA":"مرحله"},
    "lives":        {"EN":"Lives",          "FA":"جان"},
    "accuracy":     {"EN":"Accuracy",       "FA":"دقت"},
    "buildings_hit":{"EN":"Hits",           "FA":"اصابت"},
    "theme":        {"EN":"Theme",          "FA":"پوسته"},
    "language":     {"EN":"Language",       "FA":"زبان"},
    "day":          {"EN":"Day",            "FA":"روز"},
    "night":        {"EN":"Night",          "FA":"شب"},
    "desert":       {"EN":"Desert",         "FA":"بیابان"},
    "arctic":       {"EN":"Arctic",         "FA":"قطبی"},
    "select_jet":   {"EN":"Select Jet",     "FA":"انتخاب جت"},
    "select_bomb":  {"EN":"Select Bomb",    "FA":"انتخاب بمب"},
    "wind":         {"EN":"Wind",           "FA":"باد"},
    "time":         {"EN":"Time",           "FA":"زمان"},
    "bombs":        {"EN":"Bombs",          "FA":"بمب"},
    "target":       {"EN":"Target",         "FA":"هدف"},
    "Standard":     {"EN":"Standard",       "FA":"معمولی"},
    "Heavy Bomb":   {"EN":"Heavy Bomb",     "FA":"بمب سنگین"},
    "Cluster":      {"EN":"Cluster",        "FA":"خوشه‌ای"},
    "Napalm":       {"EN":"Napalm",         "FA":"ناپالم"},
    "Bunker Buster":{"EN":"Bunker Buster",  "FA":"باکر باستر"},
    "Thermobaric":  {"EN":"Thermobaric",    "FA":"ترموباریک"},
    "EMP Bomb":     {"EN":"EMP Bomb",       "FA":"بمب EMP"},
    "Guided Missile":{"EN":"Guided",        "FA":"هدایت‌شده"},
    "Vacuum Bomb":  {"EN":"Vacuum Bomb",    "FA":"بمب خلأ"},
    "Hypersonic":   {"EN":"Hypersonic",     "FA":"فراصوت"},
    "usa_jets":     {"EN":"🇺🇸 USA Jets",   "FA":"🇺🇸 جت‌های آمریکا"},
    "rus_jets":     {"EN":"🇷🇺 Russia Jets", "FA":"🇷🇺 جت‌های روسیه"},
    "chn_jets":     {"EN":"🇨🇳 China Jets",  "FA":"🇨🇳 جت‌های چین"},
    "basic_bombs":  {"EN":"Basic Bombs",    "FA":"بمب‌های پایه"},
    "adv_bombs":    {"EN":"Advanced",       "FA":"پیشرفته"},
    "special_bombs":{"EN":"Special",        "FA":"ویژه"},
    "need_accuracy":{"EN":"Need {a}% accuracy to complete!","FA":"برای تکمیل به {a}٪ دقت نیاز دارید!"},
}

# ═══════════════════════════════════════════════════════════════
#  THEME PALETTES
# ═══════════════════════════════════════════════════════════════
THEME_PAL = {
    Theme.DAY: {
        "sky_top":QColor(40,110,220),"sky_bot":QColor(140,200,255),
        "ground":QColor(40,130,40),"ground2":QColor(30,100,30),
        "road":QColor(70,70,70),"mountain":QColor(100,130,80),
        "cloud":QColor(255,255,255,200),
    },
    Theme.NIGHT: {
        "sky_top":QColor(5,5,20),"sky_bot":QColor(15,15,60),
        "ground":QColor(20,50,20),"ground2":QColor(10,35,10),
        "road":QColor(40,40,40),"mountain":QColor(30,40,25),
        "cloud":QColor(60,60,90,180),
    },
    Theme.DESERT: {
        "sky_top":QColor(180,120,40),"sky_bot":QColor(230,200,130),
        "ground":QColor(200,160,80),"ground2":QColor(170,130,60),
        "road":QColor(150,120,70),"mountain":QColor(160,120,60),
        "cloud":QColor(240,220,180,150),
    },
    Theme.ARCTIC: {
        "sky_top":QColor(150,190,230),"sky_bot":QColor(200,230,255),
        "ground":QColor(220,235,255),"ground2":QColor(190,210,240),
        "road":QColor(160,180,210),"mountain":QColor(200,220,250),
        "cloud":QColor(255,255,255,210),
    },
}

# ═══════════════════════════════════════════════════════════════
#  LEVEL CONFIG
# ═══════════════════════════════════════════════════════════════
def get_level_config(level: int) -> dict:
    configs = {
        1: {"name":"Training Ground","theme":Theme.DAY,
            "buildings":12,"types":["house","house","house","small_office"],
            "target_score":400,"time":90,"enemies":0,"wind":0,
            "min_accuracy":0,"destroy_all_accuracy":60,
            "bomb_bonus":{BombType.STANDARD:10,BombType.HEAVY:4}},
        2: {"name":"Industrial Zone","theme":Theme.DAY,
            "buildings":16,"types":["office","factory","house","warehouse"],
            "target_score":700,"time":100,"enemies":2,"wind":1,
            "min_accuracy":30,"destroy_all_accuracy":65,
            "bomb_bonus":{BombType.STANDARD:8,BombType.HEAVY:4,BombType.CLUSTER:4}},
        3: {"name":"Desert Base","theme":Theme.DESERT,
            "buildings":18,"types":["bunker","factory","warehouse","office"],
            "target_score":1100,"time":110,"enemies":3,"wind":2,
            "min_accuracy":40,"destroy_all_accuracy":70,
            "bomb_bonus":{BombType.STANDARD:6,BombType.HEAVY:4,
                         BombType.CLUSTER:4,BombType.NAPALM:3}},
        4: {"name":"Night City","theme":Theme.NIGHT,
            "buildings":22,"types":["skyscraper","office","factory","bunker"],
            "target_score":1600,"time":120,"enemies":4,"wind":2,
            "min_accuracy":50,"destroy_all_accuracy":75,
            "bomb_bonus":{BombType.STANDARD:6,BombType.HEAVY:4,
                         BombType.BUNKER:2,BombType.GUIDED:3}},
        5: {"name":"Arctic Fortress","theme":Theme.ARCTIC,
            "buildings":24,"types":["bunker","skyscraper","factory","warehouse"],
            "target_score":2200,"time":130,"enemies":5,"wind":3,
            "min_accuracy":55,"destroy_all_accuracy":80,
            "bomb_bonus":{BombType.HEAVY:4,BombType.THERMOBAR:3,
                         BombType.EMP:3,BombType.VACUUM:2}},
        6: {"name":"Mega City","theme":Theme.DAY,
            "buildings":28,"types":["skyscraper","skyscraper","office","bunker"],
            "target_score":3000,"time":140,"enemies":6,"wind":3,
            "min_accuracy":60,"destroy_all_accuracy":85,
            "bomb_bonus":{BombType.GUIDED:4, BombType.VACUUM:2,
                          BombType.HYPERSONIC:1, BombType.THERMOBAR:3,
                          BombType.NUCLEAR:1}},   # ← اضافه شد

    }
    if level in configs:
        return configs[level]

    # Procedural levels 7+
    t  = [Theme.DAY,Theme.NIGHT,Theme.DESERT,Theme.ARCTIC][(level-1)%4]
    nb = min(12 + level*3, 40)
    return {
        "name":f"Level {level}",
        "theme":t,
        "buildings":nb,
        "types":["skyscraper","bunker","factory","office"],
        "target_score":3000 + (level-6)*800,
        "time":150,
        "enemies":min(level, 10),
        "wind":min((level-1)//3, 4),
        "min_accuracy":min(40 + level*4, 70),
        "destroy_all_accuracy":min(60 + level*3, 90),
        "bomb_bonus":{BombType.GUIDED:3,BombType.VACUUM:2,
                     BombType.HYPERSONIC:1,BombType.THERMOBAR:2,BombType.NUCLEAR:1,},
    }

# ═══════════════════════════════════════════════════════════════
#  DATA CLASSES
# ═══════════════════════════════════════════════════════════════
class Particle:
    __slots__ = ("x","y","vx","vy","life","max_life","color","size","gravity")
    def __init__(self, x, y, vx, vy, life, color, size=3, gravity=0.12):
        self.x=x; self.y=y; self.vx=vx; self.vy=vy
        self.life=life; self.max_life=life
        self.color=color; self.size=size; self.gravity=gravity

    def update(self):
        self.x  += self.vx; self.y  += self.vy
        self.vy += self.gravity
        self.vx *= 0.97
        self.life -= 1

class Building:
    def __init__(self, x, ground_y, w, h, btype, theme):
        self.x        = x
        self.ground_y = ground_y
        self.w        = w
        self.h        = h
        self.btype    = btype
        self.theme    = theme
        self.hp       = self._max_hp()
        self.max_hp   = self.hp
        self.destroyed= False
        self.debris    = []
        self.fire_particles = []
        self.color    = self._base_color()
        self.windows  = self._gen_windows()
        self.on_fire  = False
        self.fire_timer = 0

    def _max_hp(self):
        return {"house":60,"small_office":80,"office":120,"factory":150,
                "warehouse":100,"skyscraper":200,"bunker":300}.get(self.btype, 80)

    def _base_color(self):
        palettes = {
            Theme.DAY:    {"house":QColor(180,120,80),"small_office":QColor(150,160,180),
                           "office":QColor(100,130,180),"factory":QColor(120,110,100),
                           "warehouse":QColor(140,130,110),"skyscraper":QColor(80,120,160),
                           "bunker":QColor(90,95,80)},
            Theme.NIGHT:  {"house":QColor(80,60,40),"small_office":QColor(50,60,80),
                           "office":QColor(40,60,100),"factory":QColor(60,55,50),
                           "warehouse":QColor(70,65,55),"skyscraper":QColor(30,50,80),
                           "bunker":QColor(50,55,45)},
            Theme.DESERT: {"house":QColor(200,170,120),"small_office":QColor(190,170,140),
                           "office":QColor(180,160,130),"factory":QColor(170,150,110),
                           "warehouse":QColor(190,165,130),"skyscraper":QColor(160,140,110),
                           "bunker":QColor(150,140,100)},
            Theme.ARCTIC: {"house":QColor(200,210,230),"small_office":QColor(180,200,220),
                           "office":QColor(160,190,220),"factory":QColor(170,180,200),
                           "warehouse":QColor(190,200,215),"skyscraper":QColor(150,180,220),
                           "bunker":QColor(160,170,185)},
        }
        return palettes.get(self.theme,{}).get(self.btype, QColor(140,140,140))

    def _gen_windows(self):
        wins = []
        if self.btype in ("house","small_office"):
            rows,cols = 2, max(1, self.w//22)
        elif self.btype == "skyscraper":
            rows,cols = max(3, self.h//20), max(2, self.w//18)
        else:
            rows,cols = max(2, self.h//28), max(1, self.w//24)
        wx_step = self.w / (cols+1)
        wy_step = (self.h-10) / (rows+1)
        for r in range(rows):
            for c in range(cols):
                wx = int(wx_step*(c+1)) - 4
                wy = int(wy_step*(r+1))
                wins.append((wx, wy, 8, 7))
        return wins

    def take_damage(self, dmg, particles):
        if self.destroyed:
            return False
        self.hp -= dmg
        if dmg > 60:
            self.on_fire = True
        cx = self.x + self.w//2
        gy = self.ground_y
        # Debris particles
        for _ in range(min(int(dmg//3)+4, 20)):
            particles.append(Particle(
                cx + random.randint(-self.w//2, self.w//2),
                gy - random.randint(0, self.h),
                random.uniform(-4, 4), random.uniform(-6, -1),
                random.randint(20, 50),
                QColor(random.randint(80,180),random.randint(60,130),
                       random.randint(40,100)), random.randint(3,7)
            ))
        if dmg > 50:
            for _ in range(8):
                particles.append(Particle(
                    cx, gy - self.h//2,
                    random.uniform(-5, 5), random.uniform(-8, -2),
                    random.randint(30, 60),
                    QColor(255, random.randint(80,180), 20),
                    random.randint(4, 8)
                ))
        if self.hp <= 0:
            self.destroyed = True
            for _ in range(30):
                particles.append(Particle(
                    cx + random.randint(-self.w//2, self.w//2),
                    gy - random.randint(0, self.h),
                    random.uniform(-6, 6), random.uniform(-10, -2),
                    random.randint(40, 90),
                    QColor(random.randint(60,200), random.randint(30,100),
                           random.randint(10,50)), random.randint(4,9)
                ))
            return True
        return False

    def draw(self, p: QPainter):
        if self.destroyed:
            self._draw_rubble(p); return
        x  = self.x
        gy = self.ground_y
        w  = self.w
        h  = self.h
        hp_ratio = self.hp / self.max_hp

        # Damage tint
        base = QColor(self.color)
        if hp_ratio < 0.5:
            f = hp_ratio * 2
            base = QColor(
                int(base.red()*f   + 80*(1-f)),
                int(base.green()*f + 40*(1-f)),
                int(base.blue()*f  + 30*(1-f)),
            )

        if self.btype == "house":
            self._draw_house(p, x, gy, w, h, base)
        elif self.btype == "skyscraper":
            self._draw_skyscraper(p, x, gy, w, h, base)
        elif self.btype == "bunker":
            self._draw_bunker(p, x, gy, w, h, base)
        elif self.btype == "factory":
            self._draw_factory(p, x, gy, w, h, base)
        else:
            self._draw_generic(p, x, gy, w, h, base)

        # HP bar
        if self.hp < self.max_hp:
            bar_w = w - 4
            bar_h = 5
            bx    = x + 2
            by    = gy - h - 10
            p.setBrush(QBrush(QColor(60,0,0))); p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(bx, by, bar_w, bar_h)
            hp_c = QColor(int(220*(1-hp_ratio)), int(220*hp_ratio), 20)
            p.setBrush(QBrush(hp_c))
            p.drawRect(bx, by, int(bar_w*hp_ratio), bar_h)

        # Fire effect
        if self.on_fire:
            self.fire_timer += 1
            for _ in range(2):
                fx = x + random.randint(2, w-2)
                fy = gy - random.randint(10, h)
                self.fire_particles.append(Particle(
                    fx, fy,
                    random.uniform(-1.5,1.5), random.uniform(-3,-1),
                    random.randint(15,30),
                    QColor(255,random.randint(60,180),10),3,0.0
                ))
            for fp in self.fire_particles[:]:
                fp.update()
                if fp.life <= 0:
                    self.fire_particles.remove(fp)
                else:
                    a = int(255 * fp.life / fp.max_life)
                    c = QColor(fp.color.red(), fp.color.green(), fp.color.blue(), a)
                    p.setBrush(QBrush(c)); p.setPen(Qt.PenStyle.NoPen)
                    p.drawEllipse(int(fp.x), int(fp.y), fp.size+1, fp.size+1)

    def _draw_house(self, p, x, gy, w, h, base):
        bh = int(h * 0.6)
        p.setBrush(QBrush(base)); p.setPen(QPen(QColor(0,0,0,60), 1))
        p.drawRect(x, gy-bh, w, bh)
        # Roof
        roof_pts = QPolygon([
            QPoint(x-4, gy-bh),
            QPoint(x+w//2, gy-h),
            QPoint(x+w+4, gy-bh),
        ])
        rc = QColor(min(base.red()+30,255), base.green()//2, base.blue()//2)
        p.setBrush(QBrush(rc)); p.setPen(QPen(QColor(0,0,0,80), 1))
        p.drawPolygon(roof_pts)
        # Door
        dw,dh = max(8, w//4), max(12, bh//2)
        p.setBrush(QBrush(QColor(80,50,20)))
        p.drawRect(x + w//2 - dw//2, gy-dh, dw, dh)
        # Windows
        wc = QColor(200,230,255,200) if self.theme != Theme.NIGHT else QColor(255,240,100,200)
        p.setBrush(QBrush(wc)); p.setPen(Qt.PenStyle.NoPen)
        for wx,wy,ww,wh in self.windows[:2]:
            p.drawRect(x+wx, gy-bh+wy, ww, wh)

    def _draw_skyscraper(self, p, x, gy, w, h, base):
        grad = QLinearGradient(float(x), float(gy-h), float(x+w), float(gy))
        grad.setColorAt(0, QColor(min(base.red()+40,255),min(base.green()+40,255),min(base.blue()+40,255)))
        grad.setColorAt(1, base)
        p.setBrush(QBrush(grad)); p.setPen(QPen(QColor(0,0,0,80), 1))
        p.drawRect(x, gy-h, w, h)
        # Antenna
        p.setPen(QPen(QColor(180,180,180), 2))
        p.drawLine(x+w//2, gy-h, x+w//2, gy-h-20)
        # Windows
        wc = QColor(200,230,255,200) if self.theme != Theme.NIGHT else QColor(255,240,100,220)
        dark_wc = QColor(40,40,60,200)
        p.setPen(Qt.PenStyle.NoPen)
        for wx,wy,ww,wh in self.windows:
            c = wc if random.random() > 0.25 else dark_wc
            p.setBrush(QBrush(c))
            p.drawRect(x+wx, gy-h+wy, ww, wh)

    def _draw_bunker(self, p, x, gy, w, h, base):
        # Rounded fortified shape
        p.setBrush(QBrush(base)); p.setPen(QPen(QColor(0,0,0,100), 2))
        p.drawRoundedRect(x, gy-h, w, h, 4, 4)
        # Battlements
        batt_w = max(6, w//5)
        for i in range(4):
            bx2 = x + i*(w//4)
            p.setBrush(QBrush(QColor(base.red()-10,base.green()-10,base.blue()-10)))
            p.drawRect(bx2, gy-h-8, batt_w, 10)
        # Slit windows
        p.setBrush(QBrush(QColor(10,10,10))); p.setPen(Qt.PenStyle.NoPen)
        for wx,wy,ww,wh in self.windows:
            p.drawRect(x+wx, gy-h+wy, ww, max(3, wh//2))

    def _draw_factory(self, p, x, gy, w, h, base):
        p.setBrush(QBrush(base)); p.setPen(QPen(QColor(0,0,0,70), 1))
        p.drawRect(x, gy-h, w, h)
        # Chimney
        cw = max(8, w//6)
        ch = int(h * 0.5)
        p.setBrush(QBrush(QColor(80,80,80)))
        p.drawRect(x + w - cw - 4, gy-h-ch, cw, ch)
        p.setBrush(QBrush(QColor(60,60,60)))
        p.drawRect(x + w//4, gy-h-int(ch*0.7), cw-2, int(ch*0.7))
        # Windows (large industrial)
        p.setBrush(QBrush(QColor(180,200,220,160))); p.setPen(Qt.PenStyle.NoPen)
        for wx,wy,ww,wh in self.windows:
            p.drawRect(x+wx, gy-h+wy, ww+4, wh+4)

    def _draw_generic(self, p, x, gy, w, h, base):
        p.setBrush(QBrush(base)); p.setPen(QPen(QColor(0,0,0,60), 1))
        p.drawRect(x, gy-h, w, h)
        wc = QColor(200,220,255,180)
        p.setBrush(QBrush(wc)); p.setPen(Qt.PenStyle.NoPen)
        for wx,wy,ww,wh in self.windows:
            p.drawRect(x+wx, gy-h+wy, ww, wh)

    def _draw_rubble(self, p: QPainter):
        x  = self.x
        gy = self.ground_y
        w  = self.w
        p.setBrush(QBrush(QColor(90,75,60))); p.setPen(Qt.PenStyle.NoPen)
        rubble_h = max(8, self.h//6)
        pts = QPolygon([
            QPoint(x-3,    gy),
            QPoint(x+w//4, gy-rubble_h),
            QPoint(x+w//2, gy-rubble_h+4),
            QPoint(x+3*w//4,gy-rubble_h+2),
            QPoint(x+w+3,  gy),
        ])
        p.drawPolygon(pts)
        p.setBrush(QBrush(QColor(70,60,50)))
        for i in range(0, w, max(6, w//6)):
            sz = random.randint(4, max(5,rubble_h))
            p.drawRect(x+i, gy-sz, sz+2, sz)

class Bomb:
    def __init__(self, x, y, vx, vy, btype, wind):
        self.x     = float(x)
        self.y     = float(y)
        self.vx    = float(vx)
        self.vy    = float(vy)
        self.btype = btype
        self.wind  = wind
        self.alive = True
        self.trail : list[tuple] = []
        self.t     = 0
        self.guided_target = None  # (tx, ty) for guided bombs

    def update(self, H, buildings=None):
        self.t += 1
        self.trail.append((self.x, self.y))
        if len(self.trail) > 18:
            self.trail.pop(0)

        pr = BOMB_PROPS[self.btype]

        # Guided bomb homes in on nearest building
        if self.btype == BombType.GUIDED and buildings and self.t > 5:
            if not self.guided_target:
                nearest = None; nd = 9e9
                for b in buildings:
                    if not b.destroyed:
                        d = abs(b.x + b.w//2 - self.x)
                        if d < nd: nd = d; nearest = b
                if nearest:
                    self.guided_target = (nearest.x + nearest.w//2,
                                          nearest.ground_y - nearest.h//2)
            if self.guided_target:
                tx, ty = self.guided_target
                dx = tx - self.x; dy = ty - self.y
                dist = math.hypot(dx, dy)
                if dist > 5:
                    spd = pr["speed"]
                    self.vx += (dx/dist) * 0.8
                    self.vy += (dy/dist) * 0.8
                    mag = math.hypot(self.vx, self.vy)
                    if mag > spd:
                        self.vx = self.vx/mag*spd
                        self.vy = self.vy/mag*spd

        # Hypersonic: no gravity effect
        if self.btype == BombType.HYPERSONIC:
            self.vy += 0.05
        else:
            self.vy += 0.18

        self.vx += self.wind * 0.04
        self.x  += self.vx
        self.y  += self.vy

        if self.y > H + 20 or self.x < -100 or self.x > 9999:
            self.alive = False

    def draw(self, p: QPainter):
        pr = BOMB_PROPS[self.btype]
        # Trail
        for i,(tx,ty) in enumerate(self.trail):
            a = int(180 * i/len(self.trail))
            tc = QColor(pr["blast_color"].red(), pr["blast_color"].green(),
                        pr["blast_color"].blue(), a)
            p.setBrush(QBrush(tc)); p.setPen(Qt.PenStyle.NoPen)
            sz = max(1, i//4)
            p.drawEllipse(int(tx)-sz, int(ty)-sz, sz*2, sz*2)

        # Bomb body
        bsz = {BombType.STANDARD:7, BombType.HEAVY:11, BombType.CLUSTER:5,
               BombType.NAPALM:9,   BombType.BUNKER:12, BombType.THERMOBAR:10,
               BombType.EMP:8,      BombType.GUIDED:7,  BombType.VACUUM:13,
               BombType.HYPERSONIC:6}.get(self.btype, 7)

        angle = math.degrees(math.atan2(self.vy, self.vx))
        p.save()
        p.translate(int(self.x), int(self.y))
        p.rotate(angle)
        p.setBrush(QBrush(pr["color"]))
        p.setPen(QPen(QColor(0,0,0,120), 1))

        if self.btype == BombType.HYPERSONIC:
            pts = QPolygon([QPoint(-bsz*2,0),QPoint(0,-bsz//2),
                            QPoint(bsz,0),QPoint(0,bsz//2)])
            p.drawPolygon(pts)
        elif self.btype == BombType.GUIDED:
            p.drawRect(-bsz, -bsz//2, bsz*2, bsz)
            pts = QPolygon([QPoint(-bsz,0),QPoint(-bsz-6,-4),QPoint(-bsz-6,4)])
            p.setBrush(QBrush(QColor(200,200,50)))
            p.drawPolygon(pts)
        else:
            p.drawEllipse(-bsz, -bsz//2, bsz*2, bsz)
            # Fuse
            p.setPen(QPen(QColor(220,160,40), 2))
            p.drawLine(bsz-2, -bsz//2, bsz+5, -bsz//2-6)
        p.restore()

class Explosion:
    def __init__(self, x, y, radius, btype):
        self.x      = x
        self.y      = y
        self.radius = radius
        self.btype  = btype
        self.frame  = 0
        self.max_f  = 28
        self.alive  = True

    def update(self):
        self.frame += 1
        if self.frame >= self.max_f:
            self.alive = False

    def draw(self, p: QPainter):
        pr    = BOMB_PROPS[self.btype]
        ratio = self.frame / self.max_f
        r     = int(self.radius * min(ratio * 2.5, 1.0))
        alpha = int(255 * (1 - ratio))

        # ── بمب اتمی: قارچ هسته‌ای ─────────────────────────
        if self.btype == BombType.NUCLEAR:
            # هاله بیرونی سبز/زرد
            for i in range(4):
                nr  = int(r * (1 + i * 0.3))
                na  = max(0, alpha - i * 50)
                col = QColor(200 - i*30, 255 - i*20, 50, na // 3)
                p.setBrush(QBrush(col))
                p.setPen(QPen(QColor(255, 255, 100, na), 2))
                p.drawEllipse(int(self.x)-nr, int(self.y)-nr, nr*2, nr*2)
            # مرکز سفید داغ
            grad = QRadialGradient(float(self.x), float(self.y), float(max(1, r)))
            grad.setColorAt(0.0, QColor(255, 255, 255, alpha))
            grad.setColorAt(0.2, QColor(255, 255, 150, alpha))
            grad.setColorAt(0.6, QColor(200, 255,  60, alpha // 2))
            grad.setColorAt(1.0, QColor(0, 0, 0, 0))
            p.setBrush(QBrush(grad))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(int(self.x)-r, int(self.y)-r, r*2, r*2)
            # ستون دود بالا (ساقه قارچ)
            stem_w = max(4, r // 4)
            stem_h = int(r * 1.8 * ratio)
            stem_c = QColor(180, 180, 100, alpha // 2)
            p.setBrush(QBrush(stem_c))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(int(self.x) - stem_w//2,
                       int(self.y) - stem_h,
                       stem_w, stem_h)

        elif self.btype == BombType.EMP:
            p.setBrush(Qt.BrushStyle.NoBrush)
            p.setPen(QPen(QColor(100, 200, 255, alpha), 3))
            p.drawEllipse(int(self.x)-r, int(self.y)-r, r*2, r*2)
            p.setPen(QPen(QColor(50, 150, 255, alpha//2), 8))
            p.drawEllipse(int(self.x)-int(r*0.7), int(self.y)-int(r*0.7),
                          int(r*1.4), int(r*1.4))

        elif self.btype == BombType.NAPALM:
            for i in range(5):
                fr = int(r * (0.5 + 0.1*i))
                fc = QColor(255, max(0, 180-i*40), 0, max(0, alpha-i*30))
                p.setBrush(QBrush(fc)); p.setPen(Qt.PenStyle.NoPen)
                p.drawEllipse(int(self.x)-fr, int(self.y)-fr//2, fr*2, fr)

        elif self.btype == BombType.VACUUM:
            for i in range(3):
                vr = int(r * (1 + i*0.25))
                va = max(0, alpha - i*60)
                p.setBrush(QBrush(QColor(255, 50, 20, va//4)))
                p.setPen(QPen(QColor(255, 100, 50, va), 2+i))
                p.drawEllipse(int(self.x)-vr, int(self.y)-vr, vr*2, vr*2)

        else:
            grad = QRadialGradient(float(self.x), float(self.y), float(max(1, r)))
            bc   = pr["blast_color"]
            grad.setColorAt(0.0, QColor(255, 255, 200, alpha))
            grad.setColorAt(0.3, QColor(bc.red(), bc.green(), bc.blue(), alpha))
            grad.setColorAt(0.7, QColor(bc.red()//2, bc.green()//2, 0, alpha//2))
            grad.setColorAt(1.0, QColor(0, 0, 0, 0))
            p.setBrush(QBrush(grad)); p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(int(self.x)-r, int(self.y)-r, r*2, r*2)


# ═══════════════════════════════════════════════════════════════
#  JET CLASS  — واقعی‌تر و گرافیکی‌تر
# ═══════════════════════════════════════════════════════════════
class Jet:
    def __init__(self, jtype, x, y):
        self.jtype            = jtype
        self.x                = float(x)
        self.y                = float(y)
        self.speed            = JETS[jtype]["speed"]
        self.color            = JETS[jtype]["color"]
        self.slots            = JETS[jtype]["bomb_slots"]
        self.direction        = 1
        self.contrail         : list = []
        self.engine_particles : list = []
        self.frame            = 0
        self.altitude_offset  = 0.0
        self._alt_t           = 0.0

    # ─────────────────────────────────────────────────────────
    def update(self, W, H):
        self._alt_t          += 0.04
        self.altitude_offset  = math.sin(self._alt_t) * 8

        self.x += self.speed * self.direction
        self.y  = self.y + self.altitude_offset * 0.05

        # Contrail
        self.contrail.append((self.x, self.y))
        if len(self.contrail) > 45:
            self.contrail.pop(0)

        # Engine glow particles
        ex = self.x - self.direction * 30
        ey = self.y
        num_engines = 2 if self.jtype in (
            JetType.MIG29, JetType.SU27, JetType.SU34,
            JetType.F22,   JetType.J20,  JetType.TU160
        ) else 1

        for _ in range(3 * num_engines):
            self.engine_particles.append(Particle(
                ex + random.uniform(-4, 4),
                ey + random.uniform(-4 * num_engines, 4 * num_engines),
                -self.direction * random.uniform(1.5, 4.5),
                random.uniform(-0.6, 0.6),
                random.randint(10, 22),
                QColor(220, 200, 180, 210), 4, 0.0
            ))
        self.engine_particles = [ep for ep in self.engine_particles if ep.life > 0]
        for ep in self.engine_particles:
            ep.update()

        # Wrap around screen
        if self.x > W + 100:
            self.x = -100; self.direction = 1
        elif self.x < -100:
            self.x = W + 100; self.direction = -1

        self.frame += 1

    # ─────────────────────────────────────────────────────────
    def _draw_engine_glow(self, p: QPainter, ox: int, oy: int, color: QColor):
        """رسم درخشش موتور با gradient دایره‌ای"""
        for r, alpha in [(10, 180), (7, 220), (4, 255)]:
            c = QColor(color)
            c.setAlpha(alpha)
            p.setBrush(QBrush(c))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(ox - r, oy - r, r * 2, r * 2)

    # ─────────────────────────────────────────────────────────
    def draw(self, p: QPainter):
        # ── Contrail (دنباله بخار) ───────────────────────────
        for i, (cx, cy) in enumerate(self.contrail):
            ratio = i / max(1, len(self.contrail))
            a  = int(100 * ratio)
            cs = max(1, int(ratio * 5))
            p.setBrush(QBrush(QColor(210, 220, 235, a)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(int(cx) - cs, int(cy) - cs, cs * 2, cs * 2)

        # ── دود موتور ────────────────────────────────────────
        for ep in self.engine_particles:
            a = int(180 * ep.life / max(1, ep.max_life))
            p.setBrush(QBrush(QColor(190, 185, 175, a)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(int(ep.x) - ep.size, int(ep.y) - ep.size,
                          ep.size * 2, ep.size * 2)

        p.save()
        p.translate(int(self.x), int(self.y))

        # اگر جهت چپ بود، آینه‌ای کن
        if self.direction == -1:
            p.scale(-1.0, 1.0)

        jt = self.jtype

        # ════════════════════════════════════════════════════
        #  F-16 Falcon  — جنگنده سبک تک موتوره
        # ════════════════════════════════════════════════════
        if jt == JetType.F16:
            # بدنه اصلی
            p.setBrush(QBrush(QColor(120, 155, 210)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-38,  0),
                QPoint(-20, -5),
                QPoint( 35,  0),
                QPoint(-20,  5),
            ])
            p.drawPolygon(body)

            # بال‌های دلتا
            p.setBrush(QBrush(QColor(100, 135, 190)))
            wing = QPolygon([
                QPoint(-5,  0),
                QPoint(-28, 16),
                QPoint(-22,  4),
            ])
            p.drawPolygon(wing)
            wing2 = QPolygon([
                QPoint(-5,  0),
                QPoint(-28,-16),
                QPoint(-22, -4),
            ])
            p.drawPolygon(wing2)

            # دم عمودی
            p.setBrush(QBrush(QColor(90, 120, 175)))
            tail_v = QPolygon([
                QPoint(-32,  0),
                QPoint(-26,-11),
                QPoint(-22,  0),
            ])
            p.drawPolygon(tail_v)

            # کابین خلبان (canopy)
            p.setBrush(QBrush(QColor(100, 200, 230, 200)))
            p.setPen(QPen(QColor(60, 160, 200), 1))
            p.drawEllipse(2, -5, 14, 9)

            # خط جدا کننده کابین
            p.setPen(QPen(QColor(60, 160, 200), 1))
            p.drawLine(9, -5, 9, 4)

            # درخشش موتور
            self._draw_engine_glow(p, -42, 0, QColor(255, 160, 60))

            # نوار ملیت
            p.setBrush(QBrush(QColor(200, 30, 30)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(0, -7, 8, 3)

        # ════════════════════════════════════════════════════
        #  F-22 Raptor  — جنگنده استلث پیشرفته
        # ════════════════════════════════════════════════════
        elif jt == JetType.F22:
            # بدنه‌ی پهن استلث
            p.setBrush(QBrush(QColor(95, 125, 185)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-38,  0),
                QPoint(-18, -7),
                QPoint( 36,  0),
                QPoint(-18,  7),
            ])
            p.drawPolygon(body)

            # بال‌های جارویی (swept delta)
            p.setBrush(QBrush(QColor(75, 105, 165)))
            wing_l = QPolygon([
                QPoint( 10,  0),
                QPoint(-25, 20),
                QPoint(-20,  3),
            ])
            p.drawPolygon(wing_l)
            wing_r = QPolygon([
                QPoint( 10,  0),
                QPoint(-25,-20),
                QPoint(-20, -3),
            ])
            p.drawPolygon(wing_r)

            # دم دوتایی V شکل
            p.setBrush(QBrush(QColor(65, 95, 155)))
            tail1 = QPolygon([
                QPoint(-28,  0),
                QPoint(-22,-13),
                QPoint(-18, -2),
            ])
            tail2 = QPolygon([
                QPoint(-28,  0),
                QPoint(-22, 13),
                QPoint(-18,  2),
            ])
            p.drawPolygon(tail1)
            p.drawPolygon(tail2)

            # canopy استلث (تخت‌تر)
            p.setBrush(QBrush(QColor(80, 185, 215, 190)))
            p.setPen(QPen(QColor(50, 150, 195), 1))
            p.drawEllipse(5, -6, 16, 11)

            # درخشش دو موتور
            self._draw_engine_glow(p, -42, -4, QColor(255, 140, 40))
            self._draw_engine_glow(p, -42,  4, QColor(255, 140, 40))

        # ════════════════════════════════════════════════════
        #  A-10 Warthog  — هواپیمای حمله زمینی سنگین
        # ════════════════════════════════════════════════════
        elif jt == JetType.A10:
            # بدنه ضخیم
            p.setBrush(QBrush(QColor(95, 115, 80)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-35,  0),
                QPoint(-15, -8),
                QPoint( 28,  0),
                QPoint(-15,  8),
            ])
            p.drawPolygon(body)

            # بال‌های مستقیم (straight wing)
            p.setBrush(QBrush(QColor(80, 98, 68)))
            wing_l = QPolygon([
                QPoint(-5, -1),
                QPoint(-5,-22),
                QPoint(-18, -3),
            ])
            wing_r = QPolygon([
                QPoint(-5,  1),
                QPoint(-5, 22),
                QPoint(-18,  3),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # دم T شکل
            p.setBrush(QBrush(QColor(70, 88, 60)))
            tail_h = QPolygon([
                QPoint(-35, -12),
                QPoint(-22,  -9),
                QPoint(-22, -1),
                QPoint(-35,  -1),
            ])
            tail_h2 = QPolygon([
                QPoint(-35, 12),
                QPoint(-22,  9),
                QPoint(-22,  1),
                QPoint(-35,  1),
            ])
            tail_v = QPolygon([
                QPoint(-32,  0),
                QPoint(-26,-10),
                QPoint(-22,  0),
            ])
            p.drawPolygon(tail_h)
            p.drawPolygon(tail_h2)
            p.drawPolygon(tail_v)

            # موتورهای بیرونی A-10
            p.setBrush(QBrush(QColor(50, 50, 50)))
            p.drawRect(-32, -18, 18, 6)
            p.drawRect(-32,  12, 18, 6)

            # canopy
            p.setBrush(QBrush(QColor(90, 185, 210, 185)))
            p.setPen(QPen(QColor(60, 155, 185), 1))
            p.drawEllipse(0, -7, 12, 11)

            # گلوله‌خوار GAU-8 (لوله جلویی)
            p.setBrush(QBrush(QColor(30, 30, 30)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawRect(28, -2, 12, 4)

            self._draw_engine_glow(p, -32, -15, QColor(255, 180, 80))
            self._draw_engine_glow(p, -32,  15, QColor(255, 180, 80))

        # ════════════════════════════════════════════════════
        #  B-2 Spirit  — بمب‌افکن استلث پرنده‌ی طیار
        # ════════════════════════════════════════════════════
        elif jt == JetType.B2:
            p.setBrush(QBrush(QColor(45, 45, 55)))
            p.setPen(Qt.PenStyle.NoPen)
            # بدنه مثلثی عریض (flying wing)
            fuselage = QPolygon([
                QPoint( 30,  0),
                QPoint(-10, -4),
                QPoint(-20,  0),
                QPoint(-10,  4),
            ])
            p.drawPolygon(fuselage)

            # بال‌های بزرگ پیکانی
            wing_full = QPolygon([
                QPoint( 22,  0),
                QPoint(-15, -32),
                QPoint(-30,  -8),
                QPoint(-28,  0),
            ])
            wing_full2 = QPolygon([
                QPoint( 22,  0),
                QPoint(-15, 32),
                QPoint(-30,   8),
                QPoint(-28,  0),
            ])
            p.setBrush(QBrush(QColor(40, 40, 50)))
            p.drawPolygon(wing_full)
            p.drawPolygon(wing_full2)

            # خط جدا کننده کابین
            p.setBrush(QBrush(QColor(55, 185, 200, 160)))
            p.setPen(QPen(QColor(40, 160, 180), 1))
            p.drawEllipse(8, -4, 14, 7)

            # چهار موتور B-2
            p.setBrush(QBrush(QColor(25, 25, 30)))
            p.setPen(Qt.PenStyle.NoPen)
            for my in (-18, -8, 8, 18):
                p.drawRect(-25, my - 2, 12, 4)
            for my in (-18, -8, 8, 18):
                self._draw_engine_glow(p, -25, my, QColor(240, 160, 50))

        # ════════════════════════════════════════════════════
        #  Su-27 Flanker  — جنگنده برتری هوایی روسی
        # ════════════════════════════════════════════════════
        elif jt == JetType.SU27:
            p.setBrush(QBrush(QColor(115, 130, 165)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-40,  0),
                QPoint(-15, -7),
                QPoint( 38,  0),
                QPoint(-15,  7),
            ])
            p.drawPolygon(body)

            # بال‌های بزرگ
            p.setBrush(QBrush(QColor(95, 112, 148)))
            wing_l = QPolygon([
                QPoint(  5,  0),
                QPoint(-30, 22),
                QPoint(-22,  4),
            ])
            wing_r = QPolygon([
                QPoint(  5,  0),
                QPoint(-30,-22),
                QPoint(-22, -4),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # کنارد جلویی (canard)
            p.setBrush(QBrush(QColor(105, 122, 155)))
            canard_l = QPolygon([
                QPoint(18,  0),
                QPoint( 8,  9),
                QPoint(12,  2),
            ])
            canard_r = QPolygon([
                QPoint(18,  0),
                QPoint( 8, -9),
                QPoint(12, -2),
            ])
            p.drawPolygon(canard_l)
            p.drawPolygon(canard_r)

            # دم دوتایی
            p.setBrush(QBrush(QColor(85, 100, 140)))
            tail1 = QPolygon([
                QPoint(-34,  0), QPoint(-26,-14), QPoint(-20, -2),
            ])
            tail2 = QPolygon([
                QPoint(-34,  0), QPoint(-26, 14), QPoint(-20,  2),
            ])
            p.drawPolygon(tail1)
            p.drawPolygon(tail2)

            # canopy
            p.setBrush(QBrush(QColor(100, 195, 225, 195)))
            p.setPen(QPen(QColor(70, 165, 200), 1))
            p.drawEllipse(8, -6, 15, 11)

            # دو موتور
            self._draw_engine_glow(p, -44, -5, QColor(255, 130, 30))
            self._draw_engine_glow(p, -44,  5, QColor(255, 130, 30))

        # ════════════════════════════════════════════════════
        #  Su-34 Fullback  — بمب‌افکن دوسرنشین روسی
        # ════════════════════════════════════════════════════
        elif jt == JetType.SU34:
            p.setBrush(QBrush(QColor(100, 118, 88)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-40,  0),
                QPoint(-12, -8),
                QPoint( 36,  0),
                QPoint(-12,  8),
            ])
            p.drawPolygon(body)

            # بال
            p.setBrush(QBrush(QColor(82, 98, 72)))
            wing_l = QPolygon([
                QPoint(  2, -1),
                QPoint(-28, 20),
                QPoint(-20,  3),
            ])
            wing_r = QPolygon([
                QPoint(  2,  1),
                QPoint(-28,-20),
                QPoint(-20, -3),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # کنارد
            p.setBrush(QBrush(QColor(92, 110, 80)))
            p.drawPolygon(QPolygon([QPoint(20,0),QPoint(12,8), QPoint(15,2)]))
            p.drawPolygon(QPolygon([QPoint(20,0),QPoint(12,-8),QPoint(15,-2)]))

            # canopy دوسرنشین (پهن‌تر)
            p.setBrush(QBrush(QColor(90, 180, 205, 190)))
            p.setPen(QPen(QColor(65, 155, 185), 1))
            p.drawEllipse(4, -7, 20, 12)

            # دم
            p.setBrush(QBrush(QColor(72, 88, 64)))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawPolygon(QPolygon([QPoint(-34,0),QPoint(-26,-13),QPoint(-20,-2)]))
            p.drawPolygon(QPolygon([QPoint(-34,0),QPoint(-26, 13),QPoint(-20, 2)]))

            self._draw_engine_glow(p, -44, -5, QColor(255, 145, 35))
            self._draw_engine_glow(p, -44,  5, QColor(255, 145, 35))

        # ════════════════════════════════════════════════════
        #  MiG-29 Fulcrum  — جنگنده پیشروی روسی
        # ════════════════════════════════════════════════════
        elif jt == JetType.MIG29:
            p.setBrush(QBrush(QColor(130, 140, 160)))
            p.setPen(Qt.PenStyle.NoPen)
            # بدنه دوقلو (twin-boom appearance)
            body = QPolygon([
                QPoint(-38,  0),
                QPoint(-16, -6),
                QPoint( 34,  0),
                QPoint(-16,  6),
            ])
            p.drawPolygon(body)

            # بال‌های نسبتاً بزرگ
            p.setBrush(QBrush(QColor(110, 120, 145)))
            wing_l = QPolygon([
                QPoint(  8,  0),
                QPoint(-28, 18),
                QPoint(-18,  3),
            ])
            wing_r = QPolygon([
                QPoint(  8,  0),
                QPoint(-28,-18),
                QPoint(-18, -3),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # دم دوتایی جدا (twin vertical tails)
            p.setBrush(QBrush(QColor(100, 110, 135)))
            p.drawPolygon(QPolygon([
                QPoint(-30, -5), QPoint(-24,-15), QPoint(-20,-4)
            ]))
            p.drawPolygon(QPolygon([
                QPoint(-30,  5), QPoint(-24, 15), QPoint(-20, 4)
            ]))

            # canopy
            p.setBrush(QBrush(QColor(95, 190, 220, 195)))
            p.setPen(QPen(QColor(65, 160, 195), 1))
            p.drawEllipse(6, -5, 13, 10)

            # دو موتور با فاصله
            self._draw_engine_glow(p, -42, -6, QColor(255, 120, 25))
            self._draw_engine_glow(p, -42,  6, QColor(255, 120, 25))

        # ════════════════════════════════════════════════════
        #  J-20 Mighty Dragon  — جنگنده نسل پنجم چینی
        # ════════════════════════════════════════════════════
        elif jt == JetType.J20:
            p.setBrush(QBrush(QColor(70, 90, 135)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-42,  0),
                QPoint(-16, -8),
                QPoint( 38,  0),
                QPoint(-16,  8),
            ])
            p.drawPolygon(body)

            # بال دلتا کشیده
            p.setBrush(QBrush(QColor(55, 72, 115)))
            wing_l = QPolygon([
                QPoint( 12,  0),
                QPoint(-30, 22),
                QPoint(-24,  4),
            ])
            wing_r = QPolygon([
                QPoint( 12,  0),
                QPoint(-30,-22),
                QPoint(-24, -4),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # کنارد بزرگ (ویژگی J-20)
            p.setBrush(QBrush(QColor(60, 80, 125)))
            p.drawPolygon(QPolygon([QPoint(22,0),QPoint(10,12),QPoint(15,2)]))
            p.drawPolygon(QPolygon([QPoint(22,0),QPoint(10,-12),QPoint(15,-2)]))

            # دم V
            p.setBrush(QBrush(QColor(48, 62, 105)))
            p.drawPolygon(QPolygon([QPoint(-36,0),QPoint(-28,-14),QPoint(-22,-2)]))
            p.drawPolygon(QPolygon([QPoint(-36,0),QPoint(-28, 14),QPoint(-22, 2)]))

            # canopy تخت استلث
            p.setBrush(QBrush(QColor(80, 185, 215, 185)))
            p.setPen(QPen(QColor(55, 155, 190), 1))
            p.drawEllipse(7, -6, 18, 11)

            self._draw_engine_glow(p, -46, -5, QColor(240, 120, 30))
            self._draw_engine_glow(p, -46,  5, QColor(240, 120, 30))

        # ════════════════════════════════════════════════════
        #  J-10 Vigorous Dragon  — جنگنده دلتا-کنارد چینی
        # ════════════════════════════════════════════════════
        elif jt == JetType.J10:
            p.setBrush(QBrush(QColor(88, 108, 150)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-36,  0),
                QPoint(-14, -6),
                QPoint( 33,  0),
                QPoint(-14,  6),
            ])
            p.drawPolygon(body)

            # دلتا wing
            p.setBrush(QBrush(QColor(70, 88, 130)))
            wing_l = QPolygon([
                QPoint( 8,  0),
                QPoint(-26, 18),
                QPoint(-18,  3),
            ])
            wing_r = QPolygon([
                QPoint( 8,  0),
                QPoint(-26,-18),
                QPoint(-18, -3),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # کنارد
            p.setBrush(QBrush(QColor(80, 100, 142)))
            p.drawPolygon(QPolygon([QPoint(20,0),QPoint(11, 8),QPoint(14,2)]))
            p.drawPolygon(QPolygon([QPoint(20,0),QPoint(11,-8),QPoint(14,-2)]))

            # دم عمودی
            p.setBrush(QBrush(QColor(62, 80, 122)))
            p.drawPolygon(QPolygon([QPoint(-30,0),QPoint(-24,-12),QPoint(-20,-1)]))

            # canopy
            p.setBrush(QBrush(QColor(88, 188, 218, 190)))
            p.setPen(QPen(QColor(62, 158, 192), 1))
            p.drawEllipse(5, -5, 13, 10)

            self._draw_engine_glow(p, -40, 0, QColor(255, 145, 40))

        # ════════════════════════════════════════════════════
        #  Tu-160 Blackjack  — بمب‌افکن استراتژیک غول‌پیکر
        # ════════════════════════════════════════════════════
        elif jt == JetType.TU160:
            p.setBrush(QBrush(QColor(55, 60, 72)))
            p.setPen(Qt.PenStyle.NoPen)
            body = QPolygon([
                QPoint(-50,  0),
                QPoint(-20,-10),
                QPoint( 45,  0),
                QPoint(-20, 10),
            ])
            p.drawPolygon(body)

            # بال جارویی متغیر (variable sweep — نمای ثابت)
            p.setBrush(QBrush(QColor(42, 46, 58)))
            wing_l = QPolygon([
                QPoint(  5,  0),
                QPoint(-32, 28),
                QPoint(-26,  5),
            ])
            wing_r = QPolygon([
                QPoint(  5,  0),
                QPoint(-32,-28),
                QPoint(-26, -5),
            ])
            p.drawPolygon(wing_l)
            p.drawPolygon(wing_r)

            # دم‌های افقی
            p.setBrush(QBrush(QColor(35, 38, 50)))
            tail_l = QPolygon([
                QPoint(-44,  0),
                QPoint(-38, 12),
                QPoint(-32,  2),
            ])
            tail_r = QPolygon([
                QPoint(-44,  0),
                QPoint(-38,-12),
                QPoint(-32, -2),
            ])
            p.drawPolygon(tail_l)
            p.drawPolygon(tail_r)

            # دم عمودی
            p.setBrush(QBrush(QColor(38, 42, 55)))
            p.drawPolygon(QPolygon([QPoint(-46,0),QPoint(-38,-14),QPoint(-30,-1)]))

            # canopy بمب‌افکن (بزرگ‌تر)
            p.setBrush(QBrush(QColor(80, 180, 210, 180)))
            p.setPen(QPen(QColor(55, 150, 185), 1))
            p.drawEllipse(10, -7, 22, 13)
            p.drawLine(20, -7, 20, 6)

            # ۴ موتور
            p.setBrush(QBrush(QColor(20, 20, 26)))
            p.setPen(Qt.PenStyle.NoPen)
            for mx, my in [(-30,-16),(-22,-12),(-30,16),(-22,12)]:
                p.drawRect(mx, my - 3, 14, 6)
            for mx, my in [(-30,-16),(-22,-12),(-30,16),(-22,12)]:
                self._draw_engine_glow(p, mx, my, QColor(255, 150, 40))

        # ── fallback (جت ناشناخته) ────────────────────────
        else:
            p.setBrush(QBrush(self.color))
            p.setPen(Qt.PenStyle.NoPen)
            p.drawPolygon(QPolygon([
                QPoint(-35, 0), QPoint(-10,-6),
                QPoint( 28, 0), QPoint(-10,  6),
            ]))

        p.restore()


class Cloud:
    def __init__(self, x, y, scale, speed):
        self.x=x; self.y=y; self.scale=scale; self.speed=speed
        self.blobs = [(0,0,40),(28,-8,30),(-28,-8,30),(52,5,22),(-52,5,22),(14,10,24),(-14,10,24)]

    def update(self, W):
        self.x += self.speed
        if self.x > W + 120: self.x = -120

    def draw(self, p: QPainter, cloud_color: QColor):
        p.save()
        p.translate(int(self.x), int(self.y))
        p.scale(self.scale, self.scale * 0.7)
        p.setBrush(QBrush(cloud_color)); p.setPen(Qt.PenStyle.NoPen)
        for bx,by,br in self.blobs:
            p.drawEllipse(bx-br, by-br, br*2, br*2)
        p.restore()

# ═══════════════════════════════════════════════════════════════
#  MAIN GAME WIDGET
# ═══════════════════════════════════════════════════════════════
class GameWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setMouseTracking(True)

        # Game state
        self.state         = GameState.MENU
        self.score         = 0
        self.lives         = 3
        self.current_level = 1
        self.theme         = Theme.DAY
        self.language      = Language.EN

        # Jet / bomb selection
        self.selected_jet  = JetType.F16
        self.selected_bomb = BombType.STANDARD
        self.unlocked_jets : set = {JetType.F16, JetType.MIG29}
        self.bomb_counts   : dict = {}

        # Game objects
        self.jet       : Jet      = None
        self.buildings : list     = []
        self.bombs     : list     = []
        self.explosions: list     = []
        self.particles : list     = []
        self.clouds    : list     = []

        # Stats
        self.bombs_dropped = 0
        self.bombs_hit     = 0
        self.time_left     = 90
        self.wind          = 0
        self.target_score  = 1000
        self.level_cfg     = {}

        # Accuracy requirement
        self.destroy_all_accuracy = 60
        self.min_accuracy         = 0

        # UI rects
        self._menu_btns     : dict = {}
        self._pause_btns    : dict = {}
        self._over_btns     : dict = {}
        self._complete_btns : dict = {}
        self._hud_btns      : dict = {}
        self._settings_rects: dict = {}

        # Panel visibility
        self._show_settings   = False
        self._show_jet_select = False
        self._show_bomb_select= False

        # Unlock notification
        self._unlock_msg   = ""
        self._unlock_timer = 0

        # Timer
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer.start(16)

        self._frame     = 0
        self._sec_accum = 0

        self._init_clouds()

    # ── Translation helper ────────────────────────────────────
    def t(self, key: str, **kw) -> str:
        lang = self.language.name
        s = TR.get(key, {}).get(lang, key)
        for k,v in kw.items():
            s = s.replace(f"{{{k}}}", str(v))
        return s

    # ── Cloud init ────────────────────────────────────────────
    def _init_clouds(self):
        W = max(self.width(), 800)
        self.clouds = []
        for _ in range(7):
            self.clouds.append(Cloud(
                random.randint(0, W),
                random.randint(30, 180),
                random.uniform(0.5, 1.2),
                random.uniform(0.2, 0.6)
            ))

    # ── Level start ───────────────────────────────────────────
    def _start_level(self, level: int):
        self.current_level = level
        cfg = get_level_config(level)
        self.level_cfg  = cfg
        self.theme      = cfg["theme"]
        self.wind       = cfg.get("wind", 0) * random.choice([-1,1])
        self.time_left  = cfg["time"]
        self.target_score = cfg["target_score"]
        self.destroy_all_accuracy = cfg.get("destroy_all_accuracy", 60)
        self.min_accuracy = cfg.get("min_accuracy", 0)

        # Unlock jets
        for jt, jd in JETS.items():
            if level >= jd["unlock_level"]:
                if jt not in self.unlocked_jets:
                    self.unlocked_jets.add(jt)
                    self._unlock_msg   = f"{jd['origin']} {jd['name']} unlocked!"
                    self._unlock_timer = 220

        # Unlock bombs
        for bt, bp in BOMB_PROPS.items():
            if level >= bp["unlock_level"]:
                pass  # all unlocked if level reached

        # Reset bomb counts
        self.bomb_counts = {}
        for bt, bp in BOMB_PROPS.items():
            if level >= bp["unlock_level"]:
                base = bp["count"]
                bonus = cfg.get("bomb_bonus", {}).get(bt, 0)
                self.bomb_counts[bt] = base + bonus

        # Ensure selected bomb is available
        if self.bomb_counts.get(self.selected_bomb, 0) == 0:
            for bt in BombType:
                if self.bomb_counts.get(bt, 0) > 0:
                    self.selected_bomb = bt; break

        # Buildings
        W = self.width() or 900
        H = self.height() or 600
        ground_y = int(H * 0.82)
        self.buildings = []
        n     = cfg["buildings"]
        bw    = max(30, (W - 80) // n)
        types = cfg["types"]
        for i in range(n):
            btype = random.choice(types)
            bh = {"house":55,"small_office":70,"office":90,"factory":100,
                  "warehouse":75,"skyscraper":130,"bunker":65}.get(btype,70)
            bh += random.randint(-10, 20)
            bx  = 40 + i * bw + random.randint(0, max(1, bw-30))
            bww = bw - random.randint(8, 18)
            self.buildings.append(Building(bx, ground_y, bww, bh, btype, self.theme))

        # Jet
        jt = self.selected_jet
        self.jet = Jet(jt, -50, int(H * 0.28))
        self.jet.direction = 1

        # Reset
        self.bombs      = []
        self.explosions = []
        self.particles  = []
        self.bombs_dropped = 0
        self.bombs_hit     = 0
        self._sec_accum    = 0

        self.state = GameState.PLAYING

    # ── Tick ──────────────────────────────────────────────────
    def _tick(self):
        self._frame += 1
        for c in self.clouds:
            c.update(self.width())

        if self.state != GameState.PLAYING:
            self.update(); return

        W = self.width(); H = self.height()

        # Timer
        self._sec_accum += 16
        if self._sec_accum >= 1000:
            self._sec_accum -= 1000
            self.time_left -= 1
            if self.time_left <= 0:
                self._check_level_end(timed_out=True)
                self.update(); return

        # Unlock notification
        if self._unlock_timer > 0:
            self._unlock_timer -= 1

        # Jet
        if self.jet:
            self.jet.update(W, H)

        # ── Bombs (safe rebuild – no remove inside loop) ──────
        ground_y = int(H * 0.82)
        new_bombs = []

        for bm in self.bombs:
            bm.update(H, self.buildings)

            if not bm.alive:
                continue

            if bm.y >= ground_y:
                self._trigger_explosion(bm.x, ground_y, bm.btype)
                continue

            hit = False
            for b in self.buildings:
                if b.destroyed:
                    continue
                if (b.x <= bm.x <= b.x + b.w and
                        b.ground_y - b.h <= bm.y <= b.ground_y):
                    self._trigger_explosion(bm.x, bm.y, bm.btype)
                    hit = True
                    break

            if not hit:
                new_bombs.append(bm)

        self.bombs = new_bombs
        # ─────────────────────────────────────────────────────

        # Explosions
        self.explosions = [ex for ex in self.explosions if (ex.update() or ex.alive)]

        # Particles
        self.particles = [pt for pt in self.particles if (pt.update() or pt.life > 0)]

        # ── چک: همه بمب‌ها تمام شده‌اند و هیچ بمبی در هوا نیست ──
        if self.state == GameState.PLAYING:
            all_bombs_gone = (
                len(self.bombs) == 0 and
                all(self.bomb_counts.get(bt, 0) == 0 for bt in BombType)
            )
            if all_bombs_gone:
                self._check_level_end(timed_out=False)
                self.update(); return

        self.update()



    # ── Explosion trigger ─────────────────────────────────────
    def _trigger_explosion(self, x, y, btype: BombType):
        props  = BOMB_PROPS[btype]
        radius = props["radius"]
        damage = props["damage"]

        self.explosions.append(Explosion(x, y, radius, btype))

        # بمب اتمی: ذرات و لرزش اضافی
        if btype == BombType.NUCLEAR:
            for _ in range(60):
                vx = random.uniform(-6, 6)
                vy = random.uniform(-8, -1)
                life = random.randint(40, 80)
                c = random.choice([
                    QColor(255, 255,  80),
                    QColor(255, 180,  20),
                    QColor(200, 255, 100),
                ])
                self.particles.append(
                    Particle(x, y, vx, vy, life, c,
                             random.uniform(3, 8), gravity=0.15)
                )
            # انفجار ثانویه کوچک‌تر برای جلوه مشروم
            for angle in range(0, 360, 45):
                import math as _m
                ox = int(x + radius * 0.5 * _m.cos(_m.radians(angle)))
                oy = int(y + radius * 0.3 * _m.sin(_m.radians(angle)))
                self.explosions.append(
                    Explosion(ox, oy, radius // 3, BombType.VACUUM)
                )

        # آسیب به ساختمان‌ها
        for b in self.buildings:
            if b.destroyed:
                continue
            dx   = (b.x + b.w / 2) - x
            dy   = (b.ground_y - b.h / 2) - y
            dist = math.hypot(dx, dy)
            if dist <= radius + max(b.w, b.h) * 0.4:
                destroyed = b.take_damage(damage, self.particles)

                if b.destroyed:
                    self.bombs_hit += 1

        # ذرات عمومی
        for _ in range(12):
            vx = random.uniform(-3, 3)
            vy = random.uniform(-5, -1)
            life = random.randint(20, 45)
            c = props["blast_color"]
            self.particles.append(
                Particle(x, y, vx, vy, life, c,
                         random.uniform(2, 5), gravity=0.12)
            )


    # ── Level end check ───────────────────────────────────────
    def _check_level_end(self, timed_out=False):
        alive = [b for b in self.buildings if not b.destroyed]
        total = len(self.buildings)
        destroyed_count = total - len(alive)
        pct   = int(100 * destroyed_count / max(1, total))   # درصد تخریب
        acc   = int(100 * self.bombs_hit / max(1, self.bombs_dropped))

        # اگر همه بمب‌ها تمام شده‌اند یا زمان تمام شده،
        # بررسی می‌کنیم آیا شرط حداقل تخریب (۶۰٪) برقرار است
        bombs_exhausted = (
            len(self.bombs) == 0 and
            all(self.bomb_counts.get(bt, 0) == 0 for bt in BombType)
        )

        # اگر دقت به آستانه رسید، بقیه ساختمان‌ها را هم نابود کن
        destroy_threshold = self.destroy_all_accuracy
        if acc >= destroy_threshold and not timed_out:
            for b in alive:
                b.hp = 0
                b.destroyed = True
                b.on_fire = False
            alive = []

        all_done = len(alive) == 0

        # ── شرط ۱: همه ساختمان‌ها نابود شدند → همیشه برو مرحله بعد ──
        if all_done:
            self.state = GameState.LEVEL_DONE
            return

        # ── شرط ۲: زمان تمام شد یا بمب‌ها تمام شدند ──
        if timed_out or bombs_exhausted:
            # حداقل ۶۰٪ تخریب لازم است برای پیشروی
            if pct >= 60 or self.score >= self.target_score:
                self.state = GameState.LEVEL_DONE
            else:
                # تخریب کافی نبود → کاهش جان
                self.lives -= 1
                if self.lives <= 0:
                    self.state = GameState.GAME_OVER
                else:
                    self._start_level(self.current_level)
            return

        # ── شرط ۳: امتیاز به هدف رسید (در حین بازی) ──
        if self.score >= self.target_score:
            self.state = GameState.LEVEL_DONE



    # ══════════════════════════════════════════════════════════
    #  PAINT
    # ══════════════════════════════════════════════════════════
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        W, H = self.width(), self.height()

        if self.state == GameState.MENU:
            self._draw_menu(p)
        else:
            self._draw_world(p, W, H)
            if self.state == GameState.PLAYING:
                self._draw_hud(p)
                if self._show_settings:
                    self._draw_settings_panel(p)
                elif self._show_jet_select:
                    self._draw_jet_select_panel(p)
                elif self._show_bomb_select:
                    self._draw_bomb_select_panel(p)
                if self._unlock_timer > 0 and self._unlock_msg:
                    self._draw_unlock_notification(p, self._unlock_msg)
            elif self.state == GameState.PAUSED:
                self._draw_pause(p)
            elif self.state == GameState.GAME_OVER:
                self._draw_game_over(p)
            elif self.state == GameState.LEVEL_DONE:
                self._draw_level_complete(p)
        p.end()

    # ── World ─────────────────────────────────────────────────
    def _draw_world(self, p: QPainter, W: int, H: int):
        pal      = THEME_PAL[self.theme]
        ground_y = int(H * 0.82)

        # Sky gradient
        grad = QLinearGradient(0.0, 0.0, 0.0, float(ground_y))
        grad.setColorAt(0, pal["sky_top"])
        grad.setColorAt(1, pal["sky_bot"])
        p.setBrush(QBrush(grad)); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, ground_y)

        # Stars (night)
        if self.theme == Theme.NIGHT:
            p.setPen(QPen(QColor(255,255,255,200), 1))
            random.seed(42)
            for _ in range(80):
                sx = random.randint(0, W); sy = random.randint(0, ground_y-20)
                blink = 180 + int(40*math.sin(self._frame*0.04 + sx))
                p.setPen(QPen(QColor(255,255,255,blink),1))
                p.drawPoint(sx, sy)
            random.seed()

        # Clouds
        for cl in self.clouds:
            cl.draw(p, pal["cloud"])

        # Mountains
        self._draw_mountains(p, W, ground_y, pal)

        # Ground
        grad2 = QLinearGradient(0.0, float(ground_y), 0.0, float(H))
        grad2.setColorAt(0, pal["ground"])
        grad2.setColorAt(1, pal["ground2"])
        p.setBrush(QBrush(grad2)); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, ground_y, W, H - ground_y)

        # Road line
        p.setPen(QPen(pal["road"], 3))
        p.drawLine(0, ground_y + 8, W, ground_y + 8)
        p.setPen(QPen(QColor(255,255,180,120), 2, Qt.PenStyle.DashLine))
        p.drawLine(0, ground_y + 8, W, ground_y + 8)

        # Buildings
        for b in self.buildings:
            b.draw(p)

        # Particles
        for pt in self.particles:
            a = int(255 * pt.life / pt.max_life)
            c = QColor(pt.color.red(), pt.color.green(), pt.color.blue(), a)
            p.setBrush(QBrush(c)); p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(int(pt.x)-pt.size, int(pt.y)-pt.size,
                          pt.size*2, pt.size*2)

        # Explosions
        for ex in self.explosions:
            ex.draw(p)

        # Bombs
        for bm in self.bombs:
            bm.draw(p)

        # Jet
        if self.jet:
            self.jet.draw(p)

    def _draw_mountains(self, p, W, ground_y, pal):
        mc = pal["mountain"]
        pts = QPolygon()
        xs = list(range(0, W+60, 60))
        random.seed(99)
        hs = [random.randint(30,100) for _ in xs]
        random.seed()
        pts.append(QPoint(0, ground_y))
        for x,h in zip(xs, hs):
            pts.append(QPoint(x, ground_y - h))
        pts.append(QPoint(W, ground_y))
        p.setBrush(QBrush(mc)); p.setPen(Qt.PenStyle.NoPen)
        p.drawPolygon(pts)

    # ── HUD ───────────────────────────────────────────────────
    def _draw_hud(self, p: QPainter):
        W = self.width()
        self._hud_btns.clear()

        # Top bar
        p.setBrush(QBrush(QColor(0, 0, 0, 140)))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, 44)

        # Score
        p.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255, 220, 60)))
        p.drawText(QRect(10, 0, 150, 44),
                   Qt.AlignmentFlag.AlignVCenter, f"⭐ {self.score}")

        # Level
        p.setPen(QPen(QColor(160, 220, 255)))
        p.drawText(QRect(170, 0, 140, 44),
                   Qt.AlignmentFlag.AlignVCenter, f"Lv {self.current_level}")

        # Lives
        p.setPen(QPen(QColor(255, 100, 100)))
        p.drawText(QRect(W//2 - 60, 0, 120, 44),
                   Qt.AlignmentFlag.AlignCenter, "❤ " * self.lives)

        # Time
        tc = QColor(100, 220, 100) if self.time_left > 30 else QColor(255, 100, 60)
        p.setPen(QPen(tc))
        p.drawText(QRect(W//2 + 70, 0, 100, 44),
                   Qt.AlignmentFlag.AlignVCenter, f"⏱ {self.time_left}s")

        # Wind
        wd = "→" if self.wind >= 0 else "←"
        ws = abs(self.wind)
        p.setPen(QPen(QColor(180, 230, 255)))
        p.drawText(QRect(W - 280, 0, 120, 44),
                   Qt.AlignmentFlag.AlignVCenter, f"{wd} {ws}")

        # Accuracy
        acc = int(100 * self.bombs_hit / max(1, self.bombs_dropped))
        p.setPen(QPen(QColor(200, 200, 100)))
        p.drawText(QRect(W - 160, 0, 100, 44),
                   Qt.AlignmentFlag.AlignVCenter, f"🎯 {acc}%")

        # Gear button
        gear_r = QRect(W-48, 7, 32, 30)
        p.setBrush(QBrush(QColor(50, 60, 90, 220)))
        p.setPen(QPen(QColor(100, 130, 200), 1))
        p.drawRoundedRect(gear_r, 6, 6)
        p.setFont(QFont("Arial", 16))
        p.setPen(QPen(QColor(200, 200, 255)))
        p.drawText(gear_r, Qt.AlignmentFlag.AlignCenter, "⚙")
        self._hud_btns["settings"] = gear_r

        # ── نوار درصد تخریب ─────────────────────────────────
        total           = len(self.buildings)
        destroyed_count = sum(1 for b in self.buildings if b.destroyed)
        destruction_pct = (destroyed_count * 100 // total) if total > 0 else 0
        remaining       = max(0, 60 - destruction_pct)   # تا شرط ۶۰٪

        bar_x = 10
        bar_y = 48
        bar_w = 260
        bar_h = 10

        # پس‌زمینه
        p.setBrush(QBrush(QColor(30, 30, 30, 180)))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawRoundedRect(bar_x, bar_y, bar_w, bar_h, 4, 4)

        # پر شده
        filled_w = int(bar_w * destruction_pct / 100)
        if destruction_pct >= 60:
            bar_color = QColor(80, 220, 80)
        elif destruction_pct >= 40:
            bar_color = QColor(220, 180, 50)
        else:
            bar_color = QColor(220, 80, 60)
        p.setBrush(QBrush(bar_color))
        p.drawRoundedRect(bar_x, bar_y, filled_w, bar_h, 4, 4)

        # خط ۶۰٪
        marker_x = bar_x + int(bar_w * 0.6)
        p.setPen(QPen(QColor(255, 255, 255, 180), 2))
        p.drawLine(marker_x, bar_y, marker_x, bar_y + bar_h)

        # متن درصد
        p.setFont(QFont("Arial", 9))
        p.setPen(QPen(QColor(220, 220, 220)))
        p.drawText(QRect(bar_x, bar_y + bar_h + 2, bar_w, 16),
                   Qt.AlignmentFlag.AlignLeft,
                   f"💥 {destruction_pct}%  "
                   f"{'✅ Ready!' if destruction_pct >= 60 else f'Need {remaining}% more'}")

        # Bomb bar (bottom)
        self._draw_bomb_bar(p)


    def _draw_bomb_bar(self, p: QPainter):
        W = self.width(); H = self.height()
        bar_h = 52
        by    = H - bar_h
        p.setBrush(QBrush(QColor(0,0,0,150))); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, by, W, bar_h)

        available = [bt for bt in BombType
                     if self.current_level >= BOMB_PROPS[bt]["unlock_level"]
                     and self.bomb_counts.get(bt, 0) >= 0]
        if not available: return

        bw  = min(80, (W - 20) // len(available))
        gap = 4
        start_x = W//2 - (len(available)*(bw+gap))//2

        for i,bt in enumerate(available):
            bp  = BOMB_PROPS[bt]
            sel = self.selected_bomb == bt
            cnt = self.bomb_counts.get(bt, 0)
            bx  = start_x + i*(bw+gap)

            bg = QColor(60,35,10,220) if sel else QColor(20,20,30,160)
            p.setBrush(QBrush(bg))
            p.setPen(QPen(QColor(255,160,50) if sel else QColor(70,70,90), 2 if sel else 1))
            p.drawRoundedRect(bx, by+3, bw, bar_h-6, 6, 6)

            # Color dot
            p.setBrush(QBrush(bp["color"])); p.setPen(Qt.PenStyle.NoPen)
            p.drawEllipse(bx+5, by+10, 12, 12)

            # Name
            p.setFont(QFont("Arial", 7, QFont.Weight.Bold))
            p.setPen(QPen(QColor(255,220,180) if sel else QColor(160,160,160)))
            name_short = bp["name"].split()[0]
            p.drawText(QRect(bx+18, by+5, bw-20, 16), Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                       name_short)

            # Count
            cnt_c = QColor(100,220,100) if cnt > 0 else QColor(180,50,50)
            p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
            p.setPen(QPen(cnt_c))
            p.drawText(QRect(bx+18, by+22, bw-20, 20),
                       Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                       f"×{cnt}")

            # Hotkey
            p.setFont(QFont("Arial", 7))
            p.setPen(QPen(QColor(120,120,120)))
            keys = ["1","2","3","4","5","6","7","8","9","0"]
            if i < len(keys):
                p.drawText(QRect(bx+bw-14, by+3, 12, 12),
                           Qt.AlignmentFlag.AlignCenter, keys[i])

    # ── Menu ──────────────────────────────────────────────────
    def _draw_menu(self, p: QPainter):
        W, H = self.width(), self.height()
        self._menu_btns.clear()

        # Background
        grad = QLinearGradient(0.0, 0.0, 0.0, float(H))
        grad.setColorAt(0, QColor(5,10,30))
        grad.setColorAt(1, QColor(20,40,80))
        p.setBrush(QBrush(grad)); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, H)

        for cl in self.clouds:
            cl.draw(p, QColor(40,60,100,160))

        # Stars
        random.seed(7)
        for _ in range(60):
            sx = random.randint(0,W); sy = random.randint(0,H*2//3)
            a  = random.randint(80,220)
            p.setPen(QPen(QColor(255,255,255,a),1))
            p.drawPoint(sx,sy)
        random.seed()

        # Title
        p.setFont(QFont("Arial", 44, QFont.Weight.Black))
        p.setPen(QPen(QColor(0,0,0,80)))
        p.drawText(QRect(2,H//5+2,W,70),Qt.AlignmentFlag.AlignCenter,"✈  JET STRIKER")
        p.setPen(QPen(QColor(255,220,60)))
        p.drawText(QRect(0,H//5,W,70),Qt.AlignmentFlag.AlignCenter,"✈  JET STRIKER")

        p.setFont(QFont("Arial", 14))
        p.setPen(QPen(QColor(140,180,255)))
        p.drawText(QRect(0,H//5+72,W,28),Qt.AlignmentFlag.AlignCenter,
                   "F-16 · F-22 · A-10 · B-2 · Su-27 · Su-34 · MiG-29 · J-20 · J-10 · Tu-160")

        btns = [
            ("play",    self.t("play"),     QColor(50,150,50),  QColor(80,200,80)),
            ("settings",self.t("settings"), QColor(50,80,180),  QColor(80,120,220)),
            ("quit",    self.t("quit"),     QColor(150,40,40),  QColor(200,70,70)),
        ]
        bw,bh,gap = 280,54,12
        for i,(key,label,c1,c2) in enumerate(btns):
            bx = W//2 - bw//2
            by = H//2 + i*(bh+gap)
            grad2 = QLinearGradient(float(bx),float(by),float(bx),float(by+bh))
            grad2.setColorAt(0,c1); grad2.setColorAt(1,c2)
            rect = QRect(bx,by,bw,bh)
            p.setBrush(QBrush(grad2))
            p.setPen(QPen(QColor(255,255,255,60),1))
            p.drawRoundedRect(rect,12,12)
            p.setFont(QFont("Arial",18,QFont.Weight.Bold))
            p.setPen(QPen(QColor(255,255,255)))
            p.drawText(rect,Qt.AlignmentFlag.AlignCenter,label)
            self._menu_btns[key] = rect

    # ── Jet Select Panel ──────────────────────────────────────
    def _draw_jet_select_panel(self, p: QPainter):
        W, H = self.width(), self.height()
        self._settings_rects.clear()

        pw, ph = min(W-20, 980), min(H-60, 460)
        px = W//2 - pw//2; py = H//2 - ph//2

        p.setBrush(QBrush(QColor(8,14,38,248)))
        p.setPen(QPen(QColor(80,120,220), 2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        p.setPen(QPen(QColor(180,210,255)))
        p.drawText(QRect(px, py+10, pw, 34), Qt.AlignmentFlag.AlignCenter,
                   f"✈  {self.t('select_jet')}")

        # Nation tabs
        nations = [("USA","🇺🇸",[JetType.F16,JetType.F22,JetType.A10,JetType.B2],QColor(50,80,180)),
                   ("RUS","🇷🇺",[JetType.SU27,JetType.SU34,JetType.MIG29,JetType.TU160],QColor(180,40,40)),
                   ("CHN","🇨🇳",[JetType.J20,JetType.J10],QColor(180,30,30))]

        tab_w = pw // 3
        for ti,(nation_key, flag, jet_list, nc) in enumerate(nations):
            tab_r = QRect(px + ti*tab_w, py+44, tab_w-2, 28)
            p.setBrush(QBrush(QColor(nc.red()//3, nc.green()//3, nc.blue()//3+20, 200)))
            p.setPen(QPen(nc, 1))
            p.drawRoundedRect(tab_r, 6, 6)
            p.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            p.setPen(QPen(QColor(220,220,220)))
            p.drawText(tab_r, Qt.AlignmentFlag.AlignCenter, f"{flag} {nation_key}")

            # Jets in this nation
            col_w = (pw - 20) // max(1, len(jet_list))
            row_y = py + 80
            for ji, jt in enumerate(jet_list):
                jd    = JETS[jt]
                sel   = self.selected_jet == jt
                unlk  = jt in self.unlocked_jets
                jx    = px + 10 + ti*(pw//3) + ji * (pw//3 // max(1,len(jet_list)))
                jy    = row_y
                jw    = pw//3 // max(1,len(jet_list)) - 8
                jh    = ph - 100

                bg = QColor(30,50,30,220) if sel else QColor(18,22,40,180)
                bdr= QColor(80,220,80) if sel else QColor(50,60,90)
                p.setBrush(QBrush(bg)); p.setPen(QPen(bdr, 2 if sel else 1))
                p.drawRoundedRect(jx, jy, jw, jh, 8, 8)

                # Jet preview
                p.save()
                p.translate(jx + jw//2, jy + 60)
                p.scale(1.2, 1.2)
                tmp = Jet(jt, 0, 0)
                tmp.draw(p)
                p.restore()

                # Name
                p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
                p.setPen(QPen(QColor(255,220,100) if sel else QColor(200,200,200)))
                p.drawText(QRect(jx+2, jy+jh-80, jw-4, 20),
                           Qt.AlignmentFlag.AlignCenter, jd["name"])

                # Speed / Slots
                p.setFont(QFont("Arial", 8))
                p.setPen(QPen(QColor(160,200,255)))
                p.drawText(QRect(jx+4, jy+jh-58, jw-8, 16),
                           Qt.AlignmentFlag.AlignCenter,
                           f"⚡{jd['speed']}  💣{jd['bomb_slots']}")

                # Desc
                p.setFont(QFont("Arial", 7))
                p.setPen(QPen(QColor(140,140,160)))
                p.drawText(QRect(jx+4, jy+jh-40, jw-8, 20),
                           Qt.AlignmentFlag.AlignCenter, jd["desc"])

                # Lock overlay
                if not unlk:
                    p.setBrush(QBrush(QColor(0,0,0,150)))
                    p.setPen(Qt.PenStyle.NoPen)
                    p.drawRoundedRect(jx, jy, jw, jh, 8, 8)
                    p.setFont(QFont("Arial", 18))
                    p.setPen(QPen(QColor(200,150,50)))
                    p.drawText(QRect(jx, jy, jw, jh),
                               Qt.AlignmentFlag.AlignCenter, "🔒")
                    p.setFont(QFont("Arial", 7))
                    p.setPen(QPen(QColor(180,130,60)))
                    p.drawText(QRect(jx, jy+jh//2+16, jw, 20),
                               Qt.AlignmentFlag.AlignCenter,
                               f"Lv{jd['unlock_level']}")

                self._settings_rects[f"jet_{jt.name}"] = QRect(jx, jy, jw, jh)

        # Close button
        close_r = QRect(px+pw-40, py+6, 32, 32)
        p.setBrush(QBrush(QColor(160,30,30,220)))
        p.setPen(QPen(QColor(255,100,100), 1))
        p.drawRoundedRect(close_r, 8, 8)
        p.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255,255,255)))
        p.drawText(close_r, Qt.AlignmentFlag.AlignCenter, "✕")
        self._settings_rects["close_jet"] = close_r

    # ── Bomb Select Panel ─────────────────────────────────────
    def _draw_bomb_select_panel(self, p: QPainter):
        W, H = self.width(), self.height()
        self._settings_rects.clear()

        pw, ph = min(W-20, 980), min(H-60, 480)
        px = W//2 - pw//2; py = H//2 - ph//2

        p.setBrush(QBrush(QColor(8,14,38,248)))
        p.setPen(QPen(QColor(80,120,220), 2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        p.setPen(QPen(QColor(180,210,255)))
        p.drawText(QRect(px, py+10, pw, 34), Qt.AlignmentFlag.AlignCenter,
                   f"💣  {self.t('select_bomb')}")

        # Group bombs by tier
        tiers = [
            ("basic_bombs",   [BombType.STANDARD, BombType.HEAVY, BombType.CLUSTER, BombType.NAPALM]),
            ("adv_bombs",     [BombType.BUNKER, BombType.THERMOBAR]),
            ("special_bombs", [BombType.EMP, BombType.GUIDED, BombType.VACUUM, BombType.HYPERSONIC]),
        ]
        tier_colors = [QColor(60,90,60), QColor(90,60,20), QColor(60,20,100)]

        col_count = 5
        bw2 = (pw - 20) // col_count
        bh2 = (ph - 90) // 2
        idx = 0

        for tier_i, (tier_key, bomb_list) in enumerate(tiers):
            # Tier label
            lx = px + 10 + tier_i * (pw // 3)
            p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
            p.setPen(QPen(tier_colors[tier_i].lighter(160)))
            p.drawText(QRect(lx, py+46, pw//3-4, 18),
                       Qt.AlignmentFlag.AlignCenter, self.t(tier_key))

            for bi, bt in enumerate(bomb_list):
                bp   = BOMB_PROPS[bt]
                sel  = self.selected_bomb == bt
                unlk = self.current_level >= bp["unlock_level"]
                cnt  = self.bomb_counts.get(bt, 0)

                col  = bi % col_count
                row  = bi // col_count
                bx3  = px + 10 + idx * bw2
                if idx >= col_count:
                    bx3 = px + 10 + (idx - col_count) * bw2
                by3  = py + 64 + row * (bh2 + 6)

                bg  = QColor(40,25,8,230) if sel else QColor(16,18,32,180)
                bdr = QColor(255,160,40) if sel else QColor(50,60,90)
                p.setBrush(QBrush(bg)); p.setPen(QPen(bdr, 2 if sel else 1))
                p.drawRoundedRect(bx3, by3, bw2-6, bh2, 8, 8)

                # Color swatch
                p.setBrush(QBrush(bp["color"])); p.setPen(Qt.PenStyle.NoPen)
                p.drawEllipse(bx3+8, by3+10, 18, 18)

                # Name
                p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
                p.setPen(QPen(QColor(255,220,140) if sel else QColor(200,200,200)))
                p.drawText(QRect(bx3+30, by3+6, bw2-38, 18),
                           Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                           self.t(bp["name"]) if bp["name"] in TR else bp["name"])

                # Stats
                p.setFont(QFont("Arial", 8))
                p.setPen(QPen(QColor(140,180,255)))
                p.drawText(QRect(bx3+6, by3+30, bw2-14, 16),
                           Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                           f"💥{bp['damage']}  📏{bp['radius']}  ⚡{bp['speed']}")

                # Count
                cnt_c = QColor(100,220,100) if cnt > 0 else QColor(200,60,60)
                p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
                p.setPen(QPen(cnt_c))
                p.drawText(QRect(bx3+6, by3+bh2-22, bw2-14, 18),
                           Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                           f"×{cnt}  {bp['desc']}")

                # Lock overlay
                if not unlk:
                    p.setBrush(QBrush(QColor(0,0,0,160)))
                    p.setPen(Qt.PenStyle.NoPen)
                    p.drawRoundedRect(bx3, by3, bw2-6, bh2, 8, 8)
                    p.setFont(QFont("Arial", 16))
                    p.setPen(QPen(QColor(200,150,50)))
                    p.drawText(QRect(bx3, by3, bw2-6, bh2),
                               Qt.AlignmentFlag.AlignCenter, "🔒")
                    p.setFont(QFont("Arial", 7))
                    p.setPen(QPen(QColor(180,130,60)))
                    p.drawText(QRect(bx3, by3+bh2//2+14, bw2-6, 16),
                               Qt.AlignmentFlag.AlignCenter,
                               f"Lv{bp['unlock_level']}")

                self._settings_rects[f"bomb_{bt.name}"] = QRect(bx3, by3, bw2-6, bh2)
                idx += 1

        # Close
        close_r = QRect(px+pw-40, py+6, 32, 32)
        p.setBrush(QBrush(QColor(160,30,30,220)))
        p.setPen(QPen(QColor(255,100,100), 1))
        p.drawRoundedRect(close_r, 8, 8)
        p.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255,255,255)))
        p.drawText(close_r, Qt.AlignmentFlag.AlignCenter, "✕")
        self._settings_rects["close_bomb"] = close_r

    # ── Settings Panel ────────────────────────────────────────
    def _draw_settings_panel(self, p: QPainter):
        W, H = self.width(), self.height()
        self._settings_rects.clear()

        pw, ph = 420, 380
        px = W//2 - pw//2; py = H//2 - ph//2

        p.setBrush(QBrush(QColor(10,16,42,250)))
        p.setPen(QPen(QColor(80,120,220), 2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        p.setPen(QPen(QColor(180,210,255)))
        p.drawText(QRect(px, py+10, pw, 36), Qt.AlignmentFlag.AlignCenter,
                   f"⚙  {self.t('settings')}")

        # ── Theme ──
        p.setFont(QFont("Arial", 11))
        p.setPen(QPen(QColor(160,190,240)))
        p.drawText(QRect(px+20, py+58, 100, 28), Qt.AlignmentFlag.AlignVCenter,
                   self.t("theme") + ":")

        theme_opts = [(Theme.DAY,"day","☀"),(Theme.NIGHT,"night","🌙"),
                      (Theme.DESERT,"desert","🏜"),(Theme.ARCTIC,"arctic","❄")]
        for ti,(th, tk, icon) in enumerate(theme_opts):
            tr2 = QRect(px+130 + ti*66, py+60, 60, 26)
            sel = self.theme == th
            p.setBrush(QBrush(QColor(40,80,40,220) if sel else QColor(20,28,55,180)))
            p.setPen(QPen(QColor(80,200,80) if sel else QColor(60,70,100), 1))
            p.drawRoundedRect(tr2, 6, 6)
            p.setFont(QFont("Arial", 9, QFont.Weight.Bold if sel else QFont.Weight.Normal))
            p.setPen(QPen(QColor(220,255,220) if sel else QColor(160,170,200)))
            p.drawText(tr2, Qt.AlignmentFlag.AlignCenter, f"{icon} {self.t(tk)}")
            self._settings_rects[f"theme_{th.name}"] = tr2

        # ── Language ──
        p.setFont(QFont("Arial", 11))
        p.setPen(QPen(QColor(160,190,240)))
        p.drawText(QRect(px+20, py+106, 100, 28), Qt.AlignmentFlag.AlignVCenter,
                   self.t("language") + ":")

        for li, lang in enumerate([Language.EN, Language.FA]):
            lr = QRect(px+130 + li*80, py+108, 72, 26)
            sel = self.language == lang
            p.setBrush(QBrush(QColor(40,60,100,220) if sel else QColor(20,28,55,180)))
            p.setPen(QPen(QColor(80,140,220) if sel else QColor(60,70,100), 1))
            p.drawRoundedRect(lr, 6, 6)
            p.setFont(QFont("Arial", 10, QFont.Weight.Bold if sel else QFont.Weight.Normal))
            p.setPen(QPen(QColor(220,230,255) if sel else QColor(160,170,200)))
            p.drawText(lr, Qt.AlignmentFlag.AlignCenter,
                       "English" if lang == Language.EN else "فارسی")
            self._settings_rects[f"lang_{lang.name}"] = lr

        # ── Select Jet ──
        jet_r = QRect(px+20, py+156, pw-40, 46)
        jd    = JETS[self.selected_jet]
        p.setBrush(QBrush(QColor(20,35,70,220)))
        p.setPen(QPen(QColor(80,120,200), 1))
        p.drawRoundedRect(jet_r, 8, 8)
        # Mini preview
        p.save()
        p.translate(px+60, py+182)
        p.scale(0.9,0.9)
        tmp = Jet(self.selected_jet, 0, 0)
        tmp.draw(p)
        p.restore()
        p.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        p.setPen(QPen(QColor(200,220,255)))
        p.drawText(QRect(px+100, py+158, pw-130, 22),
                   Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                   f"{jd['origin']}  {jd['name']}")
        p.setFont(QFont("Arial", 9))
        p.setPen(QPen(QColor(140,170,220)))
        p.drawText(QRect(px+100, py+180, pw-130, 18),
                   Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                   f"⚡{jd['speed']}  💣{jd['bomb_slots']} slots  {jd['desc']}")
        change_jet_r = QRect(px+pw-110, py+166, 86, 26)
        p.setBrush(QBrush(QColor(40,80,160,220)))
        p.setPen(QPen(QColor(100,150,255),1))
        p.drawRoundedRect(change_jet_r, 6, 6)
        p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        p.setPen(QPen(QColor(200,220,255)))
        p.drawText(change_jet_r, Qt.AlignmentFlag.AlignCenter,
                   self.t("select_jet"))
        self._settings_rects["open_jet_select"] = change_jet_r

        # ── Select Bomb ──
        bomb_r = QRect(px+20, py+216, pw-40, 46)
        bp     = BOMB_PROPS[self.selected_bomb]
        p.setBrush(QBrush(QColor(35,20,8,220)))
        p.setPen(QPen(QColor(180,120,50),1))
        p.drawRoundedRect(bomb_r, 8, 8)
        p.setBrush(QBrush(bp["color"])); p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(px+36, py+229, 20, 20)
        p.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255,220,160)))
        p.drawText(QRect(px+64, py+218, pw-100, 22),
                   Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                   bp["name"])
        p.setFont(QFont("Arial", 9))
        p.setPen(QPen(QColor(200,180,140)))
        p.drawText(QRect(px+64, py+240, pw-100, 18),
                   Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter,
                   f"💥{bp['damage']}  📏{bp['radius']}  ⚡{bp['speed']}  {bp['desc']}")
        change_bomb_r = QRect(px+pw-110, py+226, 86, 26)
        p.setBrush(QBrush(QColor(100,60,10,220)))
        p.setPen(QPen(QColor(220,160,60),1))
        p.drawRoundedRect(change_bomb_r, 6, 6)
        p.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255,220,160)))
        p.drawText(change_bomb_r, Qt.AlignmentFlag.AlignCenter,
                   self.t("select_bomb"))
        self._settings_rects["open_bomb_select"] = change_bomb_r

        # ── Pause / Resume ──
        resume_r = QRect(px+20, py+282, (pw-52)//2, 42)
        p.setBrush(QBrush(QColor(30,120,30,220)))
        p.setPen(QPen(QColor(80,220,80),1))
        p.drawRoundedRect(resume_r, 8, 8)
        p.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        p.setPen(QPen(QColor(200,255,200)))
        p.drawText(resume_r, Qt.AlignmentFlag.AlignCenter, self.t("resume"))
        self._settings_rects["resume"] = resume_r

        menu_r = QRect(px+pw//2+6, py+282, (pw-52)//2, 42)
        p.setBrush(QBrush(QColor(120,30,30,220)))
        p.setPen(QPen(QColor(220,80,80),1))
        p.drawRoundedRect(menu_r, 8, 8)
        p.setPen(QPen(QColor(255,180,180)))
        p.drawText(menu_r, Qt.AlignmentFlag.AlignCenter, self.t("menu"))
        self._settings_rects["goto_menu"] = menu_r

        # ── Restart ──
        restart_r = QRect(px+20, py+334, pw-40, 36)
        p.setBrush(QBrush(QColor(60,60,20,220)))
        p.setPen(QPen(QColor(200,200,60),1))
        p.drawRoundedRect(restart_r, 8, 8)
        p.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        p.setPen(QPen(QColor(240,240,160)))
        p.drawText(restart_r, Qt.AlignmentFlag.AlignCenter, self.t("restart"))
        self._settings_rects["restart"] = restart_r

        # Close button
        close_r = QRect(px+pw-40, py+6, 32, 32)
        p.setBrush(QBrush(QColor(160,30,30,220)))
        p.setPen(QPen(QColor(255,100,100),1))
        p.drawRoundedRect(close_r, 8, 8)
        p.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        p.setPen(QPen(QColor(255,255,255)))
        p.drawText(close_r, Qt.AlignmentFlag.AlignCenter, "✕")
        self._settings_rects["close_settings"] = close_r

    # ── Pause overlay ─────────────────────────────────────────
    def _draw_pause(self, p: QPainter):
        W, H = self.width(), self.height()
        self._draw_world(p, W, H)
        p.setBrush(QBrush(QColor(0,0,0,160))); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, H)

        self._pause_btns.clear()
        pw, ph = 320, 260; px = W//2-pw//2; py = H//2-ph//2
        p.setBrush(QBrush(QColor(10,16,42,245)))
        p.setPen(QPen(QColor(80,120,220),2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 22, QFont.Weight.Black))
        p.setPen(QPen(QColor(180,210,255)))
        p.drawText(QRect(px, py+16, pw, 44), Qt.AlignmentFlag.AlignCenter,
                   f"⏸  {self.t('pause')}")

        btns = [
            ("resume",  self.t("resume"),  QColor(30,120,30), QColor(60,180,60)),
            ("restart", self.t("restart"), QColor(80,80,20),  QColor(140,140,40)),
            ("menu",    self.t("menu"),    QColor(120,30,30), QColor(180,60,60)),
        ]
        bw, bh, gap = 240, 44, 10
        for i,(key,label,c1,c2) in enumerate(btns):
            bx = px + pw//2 - bw//2
            by = py + 72 + i*(bh+gap)
            grad = QLinearGradient(float(bx),float(by),float(bx),float(by+bh))
            grad.setColorAt(0,c1); grad.setColorAt(1,c2)
            rect = QRect(bx,by,bw,bh)
            p.setBrush(QBrush(grad)); p.setPen(QPen(QColor(255,255,255,50),1))
            p.drawRoundedRect(rect,10,10)
            p.setFont(QFont("Arial",14,QFont.Weight.Bold))
            p.setPen(QPen(QColor(255,255,255)))
            p.drawText(rect,Qt.AlignmentFlag.AlignCenter,label)
            self._pause_btns[key] = rect

    # ── Game Over ─────────────────────────────────────────────
    def _draw_game_over(self, p: QPainter):
        W, H = self.width(), self.height()
        self._draw_world(p, W, H)
        p.setBrush(QBrush(QColor(0,0,0,185))); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, H)

        self._over_btns.clear()
        pw, ph = 380, 320; px = W//2-pw//2; py = H//2-ph//2
        p.setBrush(QBrush(QColor(30,8,8,245)))
        p.setPen(QPen(QColor(200,60,60),2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 26, QFont.Weight.Black))
        p.setPen(QPen(QColor(255,80,80)))
        p.drawText(QRect(px, py+16, pw, 50), Qt.AlignmentFlag.AlignCenter,
                   f"💀  {self.t('game_over')}")

        acc = int(100 * self.bombs_hit / max(1, self.bombs_dropped))
        stats = [
            (self.t("score"),        str(self.score)),
            (self.t("level"),        str(self.current_level)),
            (self.t("accuracy"),     f"{acc}%"),
            (self.t("buildings_hit"),str(self.bombs_hit)),
        ]
        p.setFont(QFont("Arial", 12))
        for i,(label,val) in enumerate(stats):
            sy = py + 80 + i*30
            p.setPen(QPen(QColor(160,170,200)))
            p.drawText(QRect(px+30, sy, 180, 26), Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter, label)
            p.setPen(QPen(QColor(255,220,100)))
            p.drawText(QRect(px+220, sy, 130, 26), Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter, val)

        btns = [
            ("restart", self.t("restart"), QColor(80,80,20),  QColor(150,150,40)),
            ("menu",    self.t("menu"),    QColor(120,30,30), QColor(200,60,60)),
        ]
        bw, bh, gap = 280, 46, 10
        for i,(key,label,c1,c2) in enumerate(btns):
            bx = px + pw//2 - bw//2
            by = py + ph - 110 + i*(bh+gap)
            grad = QLinearGradient(float(bx),float(by),float(bx),float(by+bh))
            grad.setColorAt(0,c1); grad.setColorAt(1,c2)
            rect = QRect(bx,by,bw,bh)
            p.setBrush(QBrush(grad)); p.setPen(QPen(QColor(255,255,255,50),1))
            p.drawRoundedRect(rect,10,10)
            p.setFont(QFont("Arial",14,QFont.Weight.Bold))
            p.setPen(QPen(QColor(255,255,255)))
            p.drawText(rect,Qt.AlignmentFlag.AlignCenter,label)
            self._over_btns[key] = rect

    # ── Level Complete ────────────────────────────────────────
    def _draw_level_complete(self, p: QPainter):
        W, H = self.width(), self.height()
        self._draw_world(p, W, H)
        p.setBrush(QBrush(QColor(0,0,0,165))); p.setPen(Qt.PenStyle.NoPen)
        p.drawRect(0, 0, W, H)

        self._complete_btns.clear()
        pw, ph = 400, 350; px = W//2-pw//2; py = H//2-ph//2
        p.setBrush(QBrush(QColor(8,28,10,245)))
        p.setPen(QPen(QColor(60,200,80),2))
        p.drawRoundedRect(px, py, pw, ph, 14, 14)

        p.setFont(QFont("Arial", 24, QFont.Weight.Black))
        p.setPen(QPen(QColor(80,240,100)))
        p.drawText(QRect(px, py+16, pw, 50), Qt.AlignmentFlag.AlignCenter,
                   f"🏆  {self.t('level_complete')}")

        p.setFont(QFont("Arial", 14))
        p.setPen(QPen(QColor(180,240,200)))
        p.drawText(QRect(px, py+66, pw, 28), Qt.AlignmentFlag.AlignCenter,
                   self.level_cfg.get("name",""))

        acc = int(100 * self.bombs_hit / max(1, self.bombs_dropped))
        stars = "★★★" if acc >= 80 else ("★★☆" if acc >= 50 else "★☆☆")
        p.setFont(QFont("Arial", 28))
        p.setPen(QPen(QColor(255,215,0)))
        p.drawText(QRect(px, py+94, pw, 44), Qt.AlignmentFlag.AlignCenter, stars)

        stats = [
            (self.t("score"),        str(self.score)),
            (self.t("accuracy"),     f"{acc}%"),
            (self.t("buildings_hit"),str(self.bombs_hit)),
            (self.t("time"),         f"{self.time_left}s left"),
        ]
        p.setFont(QFont("Arial", 12))
        for i,(label,val) in enumerate(stats):
            sy = py + 150 + i*30
            p.setPen(QPen(QColor(140,200,160)))
            p.drawText(QRect(px+30, sy, 190, 26),
                       Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter, label)
            p.setPen(QPen(QColor(255,230,100)))
            p.drawText(QRect(px+220, sy, 150, 26),
                       Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter, val)

        btns = [
            ("next",    self.t("next"),    QColor(20,100,20),  QColor(40,180,60)),
            ("restart", self.t("restart"), QColor(80,80,20),   QColor(150,150,40)),
            ("menu",    self.t("menu"),    QColor(100,30,30),  QColor(180,60,60)),
        ]
        bw, bh, gap = 300, 42, 8
        for i,(key,label,c1,c2) in enumerate(btns):
            bx = px + pw//2 - bw//2
            by = py + ph - 142 + i*(bh+gap)
            grad = QLinearGradient(float(bx),float(by),float(bx),float(by+bh))
            grad.setColorAt(0,c1); grad.setColorAt(1,c2)
            rect = QRect(bx,by,bw,bh)
            p.setBrush(QBrush(grad)); p.setPen(QPen(QColor(255,255,255,50),1))
            p.drawRoundedRect(rect,10,10)
            p.setFont(QFont("Arial",13,QFont.Weight.Bold))
            p.setPen(QPen(QColor(255,255,255)))
            p.drawText(rect,Qt.AlignmentFlag.AlignCenter,label)
            self._complete_btns[key] = rect

    # ── Unlock Notification ───────────────────────────────────
    def _draw_unlock_notification(self, p: QPainter, msg: str):
        W = self.width()
        alpha = min(255, self._unlock_timer * 3)
        nw, nh = 360, 44
        nx = W//2 - nw//2; ny = 50
        p.setBrush(QBrush(QColor(20,60,20,alpha)))
        p.setPen(QPen(QColor(60,220,80,alpha), 2))
        p.drawRoundedRect(nx, ny, nw, nh, 10, 10)
        p.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        p.setPen(QPen(QColor(140,255,160,alpha)))
        p.drawText(QRect(nx, ny, nw, nh), Qt.AlignmentFlag.AlignCenter,
                   f"🔓  {msg}")

    # ══════════════════════════════════════════════════════════
    #  INPUT
    # ══════════════════════════════════════════════════════════
    def mousePressEvent(self, event):
        pos = event.position().toPoint()
        btn = event.button()

        # ── MENU ──
        if self.state == GameState.MENU:
            for key, rect in self._menu_btns.items():
                if rect.contains(pos):
                    if key == "play":
                        self.score = 0; self.lives = 3
                        self._start_level(1)
                    elif key == "settings":
                        self.score = 0; self.lives = 3
                        self._start_level(1)
                        self._show_settings = True
                    elif key == "quit":
                        QApplication.quit()
            return

        # ── PLAYING ──
        if self.state == GameState.PLAYING:
            # Settings button in HUD
            if self._hud_btns.get("settings", QRect()).contains(pos):
                self._show_settings   = True
                self._show_jet_select = False
                self._show_bomb_select= False
                return

            # Settings panel interactions
            if self._show_settings or self._show_jet_select or self._show_bomb_select:
                for key, rect in self._settings_rects.items():
                    if rect.contains(pos):
                        self._handle_settings_click(key)
                return

            # Drop bomb (left click in game area)
            if btn == Qt.MouseButton.LeftButton and self.jet:
                self._drop_bomb(pos)

        # ── PAUSED ──
        elif self.state == GameState.PAUSED:
            for key, rect in self._pause_btns.items():
                if rect.contains(pos):
                    self._handle_pause_click(key)

        # ── GAME OVER ──
        elif self.state == GameState.GAME_OVER:
            for key, rect in self._over_btns.items():
                if rect.contains(pos):
                    self._handle_over_click(key)

        # ── LEVEL DONE ──
        elif self.state == GameState.LEVEL_DONE:
            for key, rect in self._complete_btns.items():
                if rect.contains(pos):
                    self._handle_complete_click(key)

    def _handle_settings_click(self, key: str):
        if key == "close_settings":
            self._show_settings    = False
        elif key == "close_jet":
            self._show_jet_select  = False
            self._show_settings    = True
        elif key == "close_bomb":
            self._show_bomb_select = False
            self._show_settings    = True
        elif key == "open_jet_select":
            self._show_settings    = False
            self._show_jet_select  = True
        elif key == "open_bomb_select":
            self._show_settings    = False
            self._show_bomb_select = True
        elif key == "resume":
            self._show_settings    = False
            self._show_jet_select  = False
            self._show_bomb_select = False
        elif key == "goto_menu":
            self._show_settings    = False
            self.state             = GameState.MENU
        elif key == "restart":
            self._show_settings    = False
            self._start_level(self.current_level)
        elif key.startswith("theme_"):
            tn = key.replace("theme_", "")
            for th in Theme:
                if th.name == tn:
                    self.theme = th
                    # Update buildings theme
                    for b in self.buildings:
                        b.theme = th
                        b.color = b._base_color()
                    break
        elif key.startswith("lang_"):
            ln = key.replace("lang_", "")
            for lg in Language:
                if lg.name == ln:
                    self.language = lg; break
        elif key.startswith("jet_"):
            jn = key.replace("jet_", "")
            for jt in JetType:
                if jt.name == jn and jt in self.unlocked_jets:
                    self.selected_jet = jt
                    H = self.height()
                    self.jet = Jet(jt, -50, int(H * 0.28))
                    self._show_jet_select = False
                    self._show_settings   = True
                    break
        elif key.startswith("bomb_"):
            bn = key.replace("bomb_", "")
            for bt in BombType:
                if bt.name == bn:
                    lvl_ok = self.current_level >= BOMB_PROPS[bt]["unlock_level"]
                    if lvl_ok:
                        self.selected_bomb = bt
                        self._show_bomb_select = False
                        self._show_settings    = True
                    break

    def _handle_pause_click(self, key: str):
        if   key == "resume":  self.state = GameState.PLAYING
        elif key == "restart": self._start_level(self.current_level)
        elif key == "menu":    self.state = GameState.MENU

    def _handle_over_click(self, key: str):
        if   key == "restart":
            self.score = 0; self.lives = 3
            self._start_level(self.current_level)
        elif key == "menu":
            self.state = GameState.MENU

    def _handle_complete_click(self, key: str):
        if   key == "next":
            self._start_level(self.current_level + 1)
        elif key == "restart":
            self._start_level(self.current_level)
        elif key == "menu":
            self.state = GameState.MENU

    def keyPressEvent(self, event):
        key = event.key()

        # Escape
        if key == Qt.Key.Key_Escape:
            if self.state == GameState.PLAYING:
                if self._show_settings or self._show_jet_select or self._show_bomb_select:
                    self._show_settings    = False
                    self._show_jet_select  = False
                    self._show_bomb_select = False
                else:
                    self.state = GameState.PAUSED
            elif self.state == GameState.PAUSED:
                self.state = GameState.PLAYING
            return

        # Pause with P
        if key == Qt.Key.Key_P:
            if self.state == GameState.PLAYING:
                self.state = GameState.PAUSED
            elif self.state == GameState.PAUSED:
                self.state = GameState.PLAYING
            return

        if self.state != GameState.PLAYING:
            return

        # Number keys → select bomb
        num_keys = {
            Qt.Key.Key_1: 0, Qt.Key.Key_2: 1, Qt.Key.Key_3: 2,
            Qt.Key.Key_4: 3, Qt.Key.Key_5: 4, Qt.Key.Key_6: 5,
            Qt.Key.Key_7: 6, Qt.Key.Key_8: 7, Qt.Key.Key_9: 8,
            Qt.Key.Key_0: 9,
        }
        if key in num_keys:
            idx = num_keys[key]
            available = [bt for bt in BombType
                         if self.current_level >= BOMB_PROPS[bt]["unlock_level"]]
            if idx < len(available):
                self.selected_bomb = available[idx]
            return

        # Space → drop bomb at jet position
        if key == Qt.Key.Key_Space and self.jet:
            center = QPoint(int(self.jet.x), int(self.jet.y + 20))
            self._drop_bomb(center)

        # Tab → cycle bomb
        if key == Qt.Key.Key_Tab:
            available = [bt for bt in BombType
                         if self.current_level >= BOMB_PROPS[bt]["unlock_level"]
                         and self.bomb_counts.get(bt, 0) > 0]
            if available:
                idx = available.index(self.selected_bomb) if self.selected_bomb in available else 0
                self.selected_bomb = available[(idx+1) % len(available)]

    def _drop_bomb(self, target_pos: QPoint):
        if not self.jet: return
        cnt = self.bomb_counts.get(self.selected_bomb, 0)
        if cnt <= 0: return

        pr = BOMB_PROPS[self.selected_bomb]
        jx = self.jet.x; jy = self.jet.y

        # Direction toward target
        dx = target_pos.x() - jx
        dy = target_pos.y() - jy
        dist = max(1.0, math.hypot(dx, dy))

        spd = pr["speed"]
        vx  = (dx / dist) * spd * 0.6 + self.jet.speed * self.jet.direction * 0.3
        vy  = max(0.5, (dy / dist) * spd * 0.8)

        bm = Bomb(jx, jy + 12, vx, vy, self.selected_bomb, self.wind)
        self.bombs.append(bm)

        # Cluster splits into 3
        if self.selected_bomb == BombType.CLUSTER:
            for spread in (-18, 18):
                bm2 = Bomb(jx, jy+12, vx + spread*0.05, vy * 0.9,
                           self.selected_bomb, self.wind)
                self.bombs.append(bm2)

        self.bomb_counts[self.selected_bomb] -= 1
        self.bombs_dropped += 1

        # Auto switch if empty
        if self.bomb_counts[self.selected_bomb] <= 0:
            for bt in BombType:
                if self.bomb_counts.get(bt, 0) > 0:
                    self.selected_bomb = bt; break


# ═══════════════════════════════════════════════════════════════
#  MAIN WINDOW
# ═══════════════════════════════════════════════════════════════
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("✈  Jet Striker  |  جت استرایکر")
        self.setMinimumSize(900, 600)
        self.resize(1100, 680)

        self.game = GameWidget()
        self.setCentralWidget(self.game)

        # Status bar
        self._sb = self.statusBar()
        self._sb.setStyleSheet(
            "QStatusBar{background:#0a0e1e;color:#6090c0;font-size:11px;}"
        )
        self._sb.showMessage(
            "LMB / Space = Drop Bomb  |  1-0 = Select Bomb  |  "
            "Tab = Next Bomb  |  P = Pause  |  Esc = Pause/Back  |  ⚙ = Settings"
        )

        # Palette
        pal = self.palette()
        pal.setColor(self.backgroundRole(), QColor(8, 12, 28))
        self.setPalette(pal)


# ═══════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Jet Striker")
    app.setStyle("Fusion")

    pal = app.palette()
    pal.setColor(pal.ColorRole.Window,      QColor(8, 12, 28))
    pal.setColor(pal.ColorRole.WindowText,  QColor(200, 210, 230))
    pal.setColor(pal.ColorRole.Base,        QColor(14, 20, 40))
    pal.setColor(pal.ColorRole.Button,      QColor(30, 45, 80))
    pal.setColor(pal.ColorRole.ButtonText,  QColor(200, 215, 240))
    app.setPalette(pal)

    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
