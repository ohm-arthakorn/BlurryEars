import numpy as np

from dsp.filters import convolve, fft_convolve

# signal for testing convolve and fft_convolve
x = np.array([1,2,3,4])
h = np.array([0.5, 0.5])

def test_convolve_matches_numpy():
    np.testing.assert_equal(convolve(x,h), np.convolve(x,h))

def test_fft_convolve_matches_numpy():
    np.testing.assert_allclose(fft_convolve(x, h), np.convolve(x, h))