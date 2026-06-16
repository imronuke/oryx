import numpy as np
import time

class Time:

    def __init__(self):
        self.run_time =0.0
        self.start = 0.0

    def on(self):
        self.start = time.perf_counter()

    def off(self):
        self.run_time += time.perf_counter() - self.start

class Simulation:
    n_group = 0
    keff = 1.0
    flux = None
    geometry = None
    t1 = Time()
    t2 = Time()
    t3 = Time()

