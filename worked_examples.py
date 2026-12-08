from fractions import Fraction
from math import sqrt


def union_probability(total, first, second, overlap):
    return Fraction(first + second - overlap, total)


def main():
    even = Fraction(3, 6)
    greater_than_four = Fraction(2, 6)
    subjects = union_probability(50, 20, 15, 5)
    second_red = Fraction(2, 4)
    sampling_error = 158 - 160
    standard_error = 5000 / sqrt(100)
    sports = union_probability(100, 40, 30, 10)
    both_aces = Fraction(4, 52) * Fraction(3, 51)
    no_defects = Fraction(98, 100) ** 5

    print(f"1. Even roll: {even}; roll above four: {greater_than_four}")
    print(f"2. Mathematics or Science: {subjects}")
    print(f"3. Second red given first red: {second_red}")
    print("4. Equal representation: sample equal numbers from each stratum.")
    print(f"5. Signed sampling error: {sampling_error} cm")
    print(f"6. Standard error of the mean: {standard_error:,.2f}")
    print(f"7. At least one sport: {sports}")
    print(f"8. Two aces without replacement: {both_aces} ({float(both_aces):.4%})")
    print(f"9. No defective bulbs, assuming independent draws: {float(no_defects):.4%}")
    print("10. Number of customers is discrete; elapsed waiting time is continuous.")
    assert subjects == sports == Fraction(3, 5)
    assert both_aces == Fraction(1, 221)
    assert standard_error == 500


if __name__ == "__main__":
    main()
