import random
from collections import defaultdict

#ternär operator einbauen 3 arten: default, tupel, dict
# differenz zu theoretisch und relative abweichung einbauen

# --- Ranks and Suits Setup ---
# Ranks: A=0, B=1, ..., M=12. This system is used for numerical comparison.
RANKS = {i: chr(65 + i) for i in range(13)}
SUITS = {i: f"Suit-{i + 1}" for i in range(4)}

# Map rank characters ('A'-'M') to numerical values (0-12) for sorting/comparison
RANK_ORDER = {rank: i for i, rank in enumerate(RANKS.values())}

##eingabe über input fehlt noch
deck_size = 52  # Total number of cards in the deck
# The highest rank is 'M' (12). The lowest is 'A' (0).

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
    """Generate a deck of 52 cards as (rank, suit) tuples."""
    # i % 13 for rank, i // 13 for suit
    return [(RANKS[i % 13], SUITS[i // 13]) for i in range(deck_size)]

def draw_hand(deck, rng):
    """Draw 5 unique cards from the deck."""
    return rng.sample(deck, 5)

# --- Helper Functions for Classification ---

def is_flush(suit_counts):
    """Check if all 5 cards have the same suit."""
    return len(suit_counts) == 1

def is_straight(rank_values):
    """
    Check if the 5 cards are in consecutive rank order (0-12).
    """
    unique_values = sorted(list(set(rank_values)))
    # Ace high Straight (10, J, Q, K, A -> 9, 10, 11, 12, 0)
    if unique_values == ['A','M', 'L', 'K', 'J']:  # Bugfix weil Ass A/0 is, zumindest in Balatro auch vor 2
        return True
    if unique_values == [0, 9, 10, 11, 12,]:
        return True
    if len(unique_values) != 5:
        return False  # Must have 5 unique ranks for a straight
    # Check for consecutive ranks by iterating through the sorted list.
    # The lowest straight (A, B, C, D, E -> 0, 1, 2, 3, 4) is handled here.
    for i in range(4):
        # If the next card's value is not exactly 1 greater than the current card's value, it's not a straight.
        if unique_values[i + 1] != unique_values[i] + 1:
            return False

    return True

# --- Main Classification Function ---

def classify_hand(hand):
    """Classify a poker hand based on standard rules (adapted for A-M ranks)."""

    # 1. Prepare data structures
    ranks = [card[0] for card in hand]

    # Count rank frequencies
    rank_counts = defaultdict(int)
    for rank in ranks:
        rank_counts[rank] += 1

    # Count suit frequencies
    suit_counts = defaultdict(int)
    for _, suit in hand:
        suit_counts[suit] += 1

    # Get numerical values for comparison (0-12)
    rank_values = [RANK_ORDER[rank] for rank in ranks]

    is_f = is_flush(suit_counts)
    is_s = is_straight(rank_values)

    # 2. Check for Top Hands (first)

    if is_s and is_f:
        # The highest straight in the A-M (0-12) system is J, K, L, M , A (ranks 9, 10, 11, 12, 0) for Royal Flush (Ace = 0)


        if rank_values == [0, 9, 10, 11, 12]:
            return "Royal Flush"
        else:
            return "Straight Flush"

    # 3. Check for Quads and Full House

    # Get a list of the counts (e.g., [4, 1] for Four of a Kind, [3, 2] for Full House)
    counts = sorted(rank_counts.values(), reverse=True)

    if counts[0] == 4:
        return "Four of a Kind"

    if len(counts) > 1 and counts[0] == 3 and counts[1] == 2:
        return "Full House"

    # 4. Check for Flush and Straight (non-flushed/non-straight)

    if is_f:
        return "Flush"

    if is_s:
        return "Straight"

    # 5. Check for Trips and Pairs

    if counts[0] == 3:
        return "Three of a Kind"

    if len(counts) > 1 and counts[0] == 2 and counts[1] == 2:
        return "Two Pair"

    if counts[0] == 2:
        return "One Pair"

    # 6. High Card (Fallback)
    return "High Card"



def main():
    try:
        REPEATS = 400000  # Number of hands to simulate
        SEED = 42  # Random seed for reproducibility

        rng = random.Random(SEED)
        deck = get_deck()
        hand_stats = defaultdict(int)

        # Simulate hands
        for _ in range(REPEATS):
            hand = draw_hand(deck, rng)
            hand_type = classify_hand(hand)
            hand_stats[hand_type] += 1

        # Output results
        print(f"STATISTIK NACH {REPEATS} HÄNDEN")

        total_hands = sum(hand_stats.values())

        # Define display order for correct poker hierarchy
        display_order = [
            "Royal Flush", "Straight Flush", "Four of a Kind", "Full House",
            "Flush", "Straight", "Three of a Kind", "Two Pair", "One Pair", "High Card"
        ]

        # Print results in order
        for hand_type in display_order:
            count = hand_stats.get(hand_type, 0)
            pct = (count / total_hands) * 100 if total_hands else 0

            # Ternary operator (default)
            theoretical_pct = theoretical[hand_type] if hand_type in theoretical else 0

            # Ternary operator (tuple)
            diff = (pct - theoretical_pct, "N/A")[hand_type not in theoretical]

            # Ternary operator (dictionary) also wenn wert da is dann berechnen sonst N/A
            relative_deviation = {
                True: (diff / theoretical_pct) * 100 if theoretical_pct else 0,
                False: "N/A"
            }[hand_type in theoretical]

            print(f"{hand_type:<15}: {count:>5} mal ({pct:.5f}%) "
                  f"Theoretisch: {theoretical_pct:.5f}% "
                  f"Differenz: {diff:.5f} "
                  f"Relative Abweichung: {relative_deviation:.5f}%")
        print("\nEndlich vorbei")

    except:
        print("Ein Fehler ist aufgetreten, welcher wird scho wurscht sein")


if __name__ == "__main__":
    main()