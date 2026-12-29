"""
This module contains the functionality of the harmony cli tool.
It computes the harmonic mean of a list of measures as follows::

    $> harmony 10.0 2.1 5.0
"""

import sys
import termcolor

from imppkg.harmonic_mean import harmonic_mean


def _parse_nums(input: list[str]) -> list[float]:
    try:
        nums = [float(m) for m in input]
    except ValueError:
        nums = []

    return nums


def _calculate_results(nums: list[float]) -> float:
    result = 0.0

    try:
        result = harmonic_mean(nums)
    except ZeroDivisionError:
        pass

    return result


def _format_output(result: float) -> str:
    return termcolor.colored(str(result), "red", "on_cyan", attrs=["bold"])


def main():
    nums = _parse_nums(sys.argv[1:])

    result = _calculate_results(nums)

    print(_format_output(result))
