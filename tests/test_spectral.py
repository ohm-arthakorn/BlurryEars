from dsp.spectral import frame_signal
import numpy as np
import pytest

# frame size = 4, hop size = 2
def test_frame_signal_make_overlapping_frame():
    np.testing.assert_equal(frame_signal(np.arange(10), 4, 2), [[0,1,2,3], [2,3,4,5], [4,5,6,7], [6,7,8,9]])