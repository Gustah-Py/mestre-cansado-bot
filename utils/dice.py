
import re
import random
from typing import Tuple

DICE_RE = re.compile(r"^(?P<n>\d+)[dD](?P<m>\d+)(?P<mod>[+-]\d+)?$")

class DiceError(ValueError):
    pass

def parse_roll(expr: str) -> Tuple[int, int, int]:
    m = DICE_RE.match(expr.replace(" ", ""))
    if not m:
        raise DiceError("Formato inválido. Use 1d20+3, 4d6, 2d8-1, etc.")
    n = int(m.group("n"))
    sides = int(m.group("m"))
    mod = int(m.group("mod")) if m.group("mod") else 0
    if n <= 0 or sides <= 0:
        raise DiceError("N e M devem ser positivos.")
    if n > 100:
        raise DiceError("N muito alto (máx 100 dados).")
    if sides > 1000:
        raise DiceError("M muito alto (máx 1000 lados).")
    return n, sides, mod

def roll(expr: str):
    n, sides, mod = parse_roll(expr)
    rolls = [random.randint(1, sides) for _ in range(n)]
    total = sum(rolls) + mod
    return total, rolls, mod

def roll_adv(expr: str):
    a, *_ = roll(expr)
    b, *_ = roll(expr)
    return max(a, b), min(a, b)

def roll_dis(expr: str):
    high, low = roll_adv(expr)
    return low, high
