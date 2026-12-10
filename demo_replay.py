"""Demonstrate four update strategies using illustrative scores."""

from isac_confirmation import IsacConfirmation


def run_demo(initial_state, scores):
    dual_state = initial_state
    two_sweep = IsacConfirmation()
    two_sweep.update(0, initial_state, lidar_available=True)
    results = []
    for sweep, score in enumerate(scores, start=1):
        direct = int(score >= 0.50)
        if score >= 0.55:
            dual_state = 1
        elif score <= 0.45:
            dual_state = 0
        confirmed = two_sweep.update(sweep, direct, lidar_available=False)
        results.append((initial_state, direct, dual_state, confirmed))
    return results


def main():
    # Illustrative scores for a standing person before a possible start.
    scores = (0.62, 0.36, 0.52, 0.61)
    results = run_demo(0, scores)
    expected = [(0, 1, 1, 0), (0, 0, 0, 0), (0, 1, 0, 0), (0, 1, 1, 1)]
    assert results == expected
    print("Sweep  Score  Hold  Direct  Dual  Two-sweep")
    for sweep, (score, states) in enumerate(zip(scores, results), start=1):
        hold, direct, dual, confirmed = states
        print(f"{sweep:>5}  {score:>5.2f}  {hold:>4}  {direct:>6}  {dual:>4}  {confirmed:>9}")


if __name__ == "__main__":
    main()
