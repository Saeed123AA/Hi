"""What happens if you screen a group of people with a given test?

Example: python3 tools/screening_calculator.py --rate 0.0071 --sensitivity 0.908 --specificity 0.97
"""
import argparse


def screen(people, rate, sensitivity, specificity):
    for name, value in (("rate", rate), ("sensitivity", sensitivity), ("specificity", specificity)):
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1")
    cancers = people * rate
    found = cancers * sensitivity
    false_alarms = (people - cancers) * (1 - specificity)
    positives = found + false_alarms
    return {
        "cancers": cancers,
        "found": found,
        "missed": cancers - found,
        "false_alarms": false_alarms,
        "chance_positive_is_cancer": found / positives if positives else 0.0,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--people", type=int, default=100000)
    p.add_argument("--rate", type=float, required=True, help="share of people who have the cancer, e.g. 0.0071")
    p.add_argument("--sensitivity", type=float, required=True)
    p.add_argument("--specificity", type=float, required=True)
    a = p.parse_args()
    r = screen(a.people, a.rate, a.sensitivity, a.specificity)
    print(f"People screened:            {a.people:,}")
    print(f"Cancers present:            {r['cancers']:,.0f}")
    print(f"Cancers found:              {r['found']:,.0f}")
    print(f"Cancers missed:             {r['missed']:,.0f}")
    print(f"False alarms:               {r['false_alarms']:,.0f}")
    print(f"Chance a positive is real:  {r['chance_positive_is_cancer']:.1%}")
