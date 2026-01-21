import random
from collections import defaultdict

# --- Ranks and Suits Setup ---
RANKS = {i: chr(65 + i) for i in range(13)}
SUITS = {i: f"Suit-{i + 1}" for i in range(4)}
RANK_ORDER = {rank: i for i, rank in enumerate(RANKS.values())}
deck_size = 52

theoretical = {
    "Royal Flush": 0.000154,
    "Straight Flush": 0.00139,
    "Four of a Kind": 0.0240,
    "Full House": 0.144,
    "Flush": 0.197,
    "Straight": 0.392,
    "Three of a Kind": 2.11,
    "Two Pair": 4.75,
    "One Pair": 42.3,
    "High Card": 50.1
}

def get_deck():
    try:
        return [(RANKS[i % 13], SUITS[i // 13]) for i in range(deck_size)]
    except KeyError as e:
        print(f"KeyError in get_deck: {e}")
        return []

def draw_hand(deck, rng):
    try:
        return rng.sample(deck, 5)
    except ValueError as e:
        print(f"ValueError in draw_hand: {e}")
        return []

def is_flush(suit_counts):
    try:
        return len(suit_counts) == 1
    except Exception as e:
        print(f"Error in is_flush: {e}")
        return False

def is_straight(rank_values):
    try:
        unique_values = sorted(set(rank_values))
        if set(unique_values) == {0, 9, 10, 11, 12}:
            return True
        if len(unique_values) != 5:
            return False
        for i in range(4):
            if unique_values[i + 1] != unique_values[i] + 1:
                return False
        return True
    except Exception as e:
        print(f"Error in is_straight: {e}")
        return False

def classify_hand(hand):
    try:
        ranks = [card[0] for card in hand]
        rank_counts = defaultdict(int)
        for rank in ranks:
            rank_counts[rank] += 1
        suit_counts = defaultdict(int)
        for _, suit in hand:
            suit_counts[suit] += 1
        rank_values = [RANK_ORDER[rank] for rank in ranks]
        is_f = is_flush(suit_counts)
        is_s = is_straight(rank_values)
        if is_s and is_f:
            if set(rank_values) == {0, 9, 10, 11, 12}:
                return "Royal Flush"
            return "Straight Flush"
        counts = sorted(rank_counts.values(), reverse=True)
        if counts[0] == 4:
            return "Four of a Kind"
        if len(counts) > 1 and counts[0] == 3 and counts[1] == 2:
            return "Full House"
        if is_f:
            return "Flush"
        if is_s:
            return "Straight"
        if counts[0] == 3:
            return "Three of a Kind"
        if len(counts) > 1 and counts[0] == 2 and counts[1] == 2:
            return "Two Pair"
        if counts[0] == 2:
            return "One Pair"
        return "High Card"
    except KeyError as e:
        print(f"KeyError in classify_hand: {e}")
        return "Error"
    except Exception as e:
        print(f"Error in classify_hand: {e}")
        return "Error"

def main():
    try:
        REPEATS = 100000
        SEED = 42
        rng = random.Random(SEED)
        deck = get_deck()
        hand_stats = defaultdict(int)
        for _ in range(REPEATS):
            hand = draw_hand(deck, rng)
            hand_type = classify_hand(hand)
            hand_stats[hand_type] += 1
        print(f"STATISTIK NACH {REPEATS} HÄNDEN")
        total_hands = sum(hand_stats.values())
        display_order = [
            "Royal Flush", "Straight Flush", "Four of a Kind", "Full House",
            "Flush", "Straight", "Three of a Kind", "Two Pair", "One Pair", "High Card"
        ]
        for hand_type in display_order:
            count = hand_stats.get(hand_type, 0)
            pct = (count / total_hands) * 100 if total_hands else 0
            theoretical_pct = theoretical[hand_type] if hand_type in theoretical else 0
            diff = (pct - theoretical_pct, "N/A")[hand_type not in theoretical]
            relative_deviation = {
                True: (diff / theoretical_pct) * 100 if theoretical_pct else 0,
                False: "N/A"
            }[hand_type in theoretical]
            print(f"{hand_type:<15}: {count:>5} mal ({pct:.5f}%) "
                  f"Theoretisch: {theoretical_pct:.5f}% "
                  f"Differenz: {diff:.5f} "
                  f"Relative Abweichung: {relative_deviation:.5f}%")
    except Exception as e:
        print(f"Unexpected error in main: {e}")
    finally:
        print("\nEndlich vorbei")

if __name__ == "__main__":
    main()