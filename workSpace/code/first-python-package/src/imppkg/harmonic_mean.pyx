def harmonic_mean(m):
    """https://en.wikipedia.org/wiki/Harmonic_mean"""
    N = len(m)

    if N == 0:
        return 0.0

    inverse_measure_sum = 0.0

    for measure in m:
        inverse_measure_sum += 1/measure

    return N/inverse_measure_sum