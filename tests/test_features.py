import numpy as np
import pytest
import scipy.fft

from dsp.features import chroma_filterbank, dct, hz_to_pitch_class

# Test hz_to_pitch_class with frequency 880 Hz
f = 880

# Test chroma filterbank with sample rate = 8000 Hz and n_fft = 2048
fb = chroma_filterbank(8000, 2048)

# Test dct() with test_array = [1, 1, 1, 1]
test_array = [1, 1, 1, 1]

def test_hz_to_pitch_class_is_9():
    assert hz_to_pitch_class(f) == 9

def test_chroma_filterbank_shape_is_12_1025():
    assert fb.shape == (12, 1025)

def test_chroma_filterbank_sum_is_1024():
    assert fb.sum() == pytest.approx(1024)

def test_chroma_filterbank_has_argmax_is_9():
    assert np.argmax(fb[:, 113]) == 9

def test_dct_matches_scipy():
    np.testing.assert_allclose(dct(test_array), scipy.fft.dct(test_array, norm="ortho"), atol=1e-8)



