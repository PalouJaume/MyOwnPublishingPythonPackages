import pytest

def harmonic_mean(m):
    N = len(m)

    if N == 0:
        return 0

    inverse_measure_sum = 0

    for measure in m:
        inverse_measure_sum += 1/measure

    return N/inverse_measure_sum

@pytest.mark.parametrize("measures, expected",
                        [([10.5, 5.6, 20.0], 9.26470588235294) , ([], 0)],
                        ids=["three measures", "empty list"])
def test_harmonic_mean(measures, expected):

    output = harmonic_mean(measures)

    assert output == expected