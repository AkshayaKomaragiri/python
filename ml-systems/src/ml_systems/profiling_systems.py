import numpy as np
from line_profiler import LineProfiler
import cProfile
def standardize():
    rng = np.random.default_rng(42)
    arr = rng.normal(loc=10.0, scale=5.0, size=(10_000, 128)).astype(np.float64)
    n_rows, n_cols = arr.shape

    mean = arr.mean(axis=0)
    std = arr.std(axis=0)
    result = (arr-mean)/std

profile = LineProfiler(standardize())
profile.print_stats()

cProfile.run("standardize()")