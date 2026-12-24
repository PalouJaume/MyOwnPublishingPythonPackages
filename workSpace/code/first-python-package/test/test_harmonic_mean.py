from imppkg.harmonic_mean import harmonic_mean
import pytest

@pytest.mark.parametrize("measures, expected",
                        [([10.5, 5.6, 20.0], 9.26470588235294) , ([], 0)],
                        ids=["three measures", "empty list"])
def test_harmonic_mean(measures, expected):

    output = harmonic_mean(measures)

    assert output == expected