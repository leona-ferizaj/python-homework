import time


def measure_execution_time(func):

    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        print(f"{func.__name__} executed in {end_time - start_time:.6f} seconds")
        return result

    return wrapper


@measure_execution_time
def sample_task():
    total = 0
    for i in range(100000):
        total += i
    return total


print("\n--- BONUS 1: DECORATOR ---")
sample_task()