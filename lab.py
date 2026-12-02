from collections import Counter
from random import Random


def roll_dice(seed: int, rolls: int = 600) -> dict[int, int]:
    rng = Random(seed)
    counts = Counter(rng.randint(1, 6) for _ in range(rolls))
    return {face: counts[face] for face in range(1, 7)}


if __name__ == "__main__":
    print(roll_dice(42))
