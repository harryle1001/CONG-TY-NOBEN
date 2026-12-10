"""Thang token φ dùng chung cho mọi script Python (hồ sơ, tài liệu, Jarvis).
Số thiết kế mới (cỡ chữ, khoảng cách, chia cột, thời lượng) lấy từ đây, không viết số tùy tiện.
Dùng: import sys; sys.path.insert(0, <gốc repo>); from phi import PHI, SPACE, split
"""
PHI = 1.61803
PHI_INV = 1 / PHI  # 0.618

SPACE = (6, 10, 16, 26, 42, 68, 110, 178, 288, 466)      # px, mỗi bậc ×φ
TYPE = (10, 16, 26, 42, 68, 110)               # px cỡ chữ (Word: 10 → 16 → 26 pt)
DURATION = (100, 162, 262, 424, 686, 1110)     # ms animation
BREAKPOINT = (420, 680, 1100, 1780)            # px
LINE_HEIGHT = PHI
SPLIT = (61.8, 38.2)                           # % chia cột/vùng/màu
RATIO = PHI                                    # khung hình 1.618:1
FIB = (1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144)


def step(base, n):
    """Bậc n của thang φ từ giá trị gốc (n âm thì nhỏ dần)."""
    return round(base * PHI ** n)


def xp_for_level(level, base=100):
    """Game: XP/độ khó nhân φ mỗi cấp."""
    return step(base, level - 1)


def split(total):
    """Chia một độ dài (vd bề rộng bảng Word) theo 61.8/38.2."""
    major = round(total * PHI_INV)
    return major, total - major
