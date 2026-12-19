import random


def rects_collide(a, b):
    """检测两个矩形实体是否发生轴对齐包围盒碰撞。"""
    return not (
        a.x + a.w < b.x
        or a.x > b.x + b.w
        or a.y + a.h < b.y
        or a.y > b.y + b.h
    )


def clamp(value, min_value, max_value):
    """将数值限制在 [min_value, max_value] 区间内；区间为空时返回 min_value。"""
    return max(min_value, min(value, max_value))


def randf(a, b):
    """返回 [a, b] 范围内的随机浮点数。"""
    return random.uniform(a, b)
