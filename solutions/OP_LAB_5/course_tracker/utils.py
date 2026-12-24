from functools import wraps
import time
import logging
import os
from contextlib import contextmanager
import tracemalloc


def setup_logging():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/course_tracker.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8",
        force=True
    )

    return logging.getLogger("CourseTracker")

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        elapsed = time.perf_counter() - start

        logging.getLogger("CourseTracker").info(
            "%s executed in %.6f seconds",
            func.__name__,
            elapsed
        )

        return result

    return wrapper

@contextmanager
def timer():
    start = time.perf_counter()

    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        logging.getLogger("CourseTracker").info(
            "Code block executed in %.6f seconds",
            elapsed
        )
        
def show_memory_usage():
    tracemalloc.start()

    current, peak = tracemalloc.get_traced_memory()

    print(f"Current memory usage: {current / 1024:.2f} KB")
    print(f"Peak memory usage: {peak / 1024:.2f} KB")

    tracemalloc.stop()