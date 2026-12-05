import numpy as np
import pytest

from dsp.similarity import cosine_similarity


def test_orthogonal_vectors_are_zero():
    assert cosine_similarity([1,0], [0,1]) == 0

def test_parallel_vectors_are_one():
    assert cosine_similarity([1,2,3], [2,4,6]) == pytest.approx(1)

def test_opposite_vectors_are_minus_one():
    assert cosine_similarity([1, 0], [-1, 0]) == -1

def test_with_45_degree_angles():
    assert cosine_similarity([1,1], [1,0]) == pytest.approx(np.sqrt(2)/2)

def test_with_zero_vector_return_is_zero():
    assert cosine_similarity([0,0], [1,2]) == 0