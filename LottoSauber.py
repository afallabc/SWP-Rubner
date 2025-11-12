#!/usr/bin/env python3
"""
Lottery simulation: draw k unique numbers from a population [min_val, min_val+pool_size)
for 'repeats' rounds. Uses in-place swap sampling (no full shuffle), counts frequencies,
and prints distribution and simple stats.

Atomic functions:
- main
- get_rand
- update_stat
- get_stat
"""

"""
For now the inputs dont have validation so it throws an error if the input is invalid
e.g. non-integer, negative, picks > pool_size, pool_size < 1 etc.
"""

"""
Author: Amadou Fall
Last Changes: 04.10.2025: Added Comments, Improved Variable inputs allowing "any" min_val and pool_size (if eligible)
"""

from array import array
import random


def get_rand(min_val: int, pool_size: int, picks: int, rng: random.Random) -> array:
    """Return 'picks' unique numbers from the pool using in-place swap sampling.

    Logic:
    - Create array pool with values [min_val .. min_val+pool_size-1].
    - For i in range(picks):
        * Pick random index j in [0, last)
        * Swap pool[j] with pool[last-1]
        * Decrease last
    - The last 'picks' elements of pool are the chosen numbers.
    """
    pool = array('I', range(min_val, min_val + pool_size))

    last = pool_size
    for _ in range(picks):
        j = rng.randrange(last)  # random index in active range
        pool[j], pool[last - 1] = pool[last - 1], pool[j]  # swap chosen with last
        last -= 1
    return pool[-picks:]

def update_stat(stats: array, draw: array, min_val: int) -> None:
    """Increment per-number counters for one draw."""
    base = min_val
    for v in draw:
        stats[v - base] += 1

def get_stat(stats: array, total_picks: int, min_val: int):
    """Return (most_val, most_cnt, least_val, least_cnt, avg_per_number)."""
    # find max/min with indices
    most_idx, most_cnt = 0, stats[0]
    least_idx, least_cnt = 0, stats[0]
    for i, c in enumerate(stats):
        if c > most_cnt:
            most_idx, most_cnt = i, c
        if c < least_cnt:
            least_idx, least_cnt = i, c
    avg = total_picks / len(stats) if len(stats) else 0.0
    return (min_val + most_idx, most_cnt, min_val + least_idx, least_cnt, avg)

def main():
    # ---- Parameters (no hard-coding elsewhere) ----
    MIN_VAL     = 0        # start of Pool (inclusive)
    POOL_SIZE   = 46       # size of Pool (0..45)
    PICKS       = 6        # numbers per draw
    REPEATS     = 6000     # number of draws
    SEED        = None     # set e.g. to 42 for reproducibility

    # Optional: quick interactive override (keep it short)
    # Comment out if not needed.
    try:
        txt = input(f"Pool start [default {MIN_VAL}]: ").strip()
        if txt: MIN_VAL = int(txt)
        txt = input(f"Pool size [default {POOL_SIZE}]: ").strip()
        if txt: POOL_SIZE = int(txt)
        txt = input(f"Picks per draw [default {PICKS}]: ").strip()
        if txt: PICKS = int(txt)
        txt = input(f"Number of draws [default {REPEATS}]: ").strip()
        if txt: REPEATS = int(txt)
    except Exception:
        pass  # keep defaults if any input fails

    rng = random.Random(SEED)

    # ---- State ----
    stats = array('I', (0 for _ in range(POOL_SIZE)))
    total_picks = REPEATS * PICKS

# ---- Simulation ----
# build 10 evenly spaced checkpoints (ceil fractions), always include REPEATS
    checkpoints = sorted({(m * REPEATS + 9) // 10 for m in range(1, 11)})
    # guard bounds
    checkpoints = [c for c in checkpoints if 1 <= c <= REPEATS]

    for r in range(1, REPEATS + 1):
        draw = get_rand(MIN_VAL, POOL_SIZE, PICKS, rng)
        update_stat(stats, draw, MIN_VAL)
        if r in checkpoints:
            print(f"Ziehung {r} abgeschlossen")

            # ---- Output ----
    print("\n" + "="*60)
    print(f"STATISTIK NACH {REPEATS} ZIEHUNGEN")
    print("="*60)

    # per-number distribution
    # kleiner Fehler: start wird statt MIN_Val auf 1 gesetzt damit 1-46 statt 0-45 ausgegeben wird.
    # Aber so wird der Fall, wenn Min_Val > 1 ist nicht berücksichtigt.
    # Müsste über den Input allgemein gelöst werden -> setzt allerdings prüfung auf falsche eingaben voraus.
    for i, cnt in enumerate(stats, start=MIN_VAL+1):
        pct = (cnt / total_picks) * 100 if total_picks else 0.0
        print(f"Zahl {i:2d}: {cnt:3d} mal gezogen ({pct:5.2f}%)")

    # extra stats
    print("\n" + "-"*40)
    print("ZUSÄTZLICHE STATISTIKEN:")
    print("-"*40)
    most_v, most_c, least_v, least_c, avg = get_stat(stats, total_picks, MIN_VAL)
    print(f"Häufigste Zahl: {most_v} ({most_c} mal)")
    print(f"Seltenste Zahl: {least_v} ({least_c} mal)")
    print(f"Durchschnitt: {avg:.2f} Ziehungen pro Zahl")
    print("\nProgramm beendet.")

if __name__ == "__main__":
    main()
