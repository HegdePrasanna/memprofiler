import time
import tracemalloc
import functools
import inspect

def profile(func):
    if inspect.iscoroutinefunction(func):
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            tracemalloc.start()
            start = time.perf_counter()
            try:
                result = await func(*args, **kwargs)
            except Exception as e:
                result = e
            current, peak = tracemalloc.get_traced_memory()
            duration = time.perf_counter() - start
            tracemalloc.stop()

            print(f"[PROFILE] {func.__name__}() took {duration:.3f}s, "
                        f"memory: {current/1024:.1f} KB, peak: {peak/1024:.1f} KB")
            return result
        return async_wrapper
    else:
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            tracemalloc.start()
            start = time.perf_counter()
            try:
                result = func(*args, **kwargs)
            except Exception as e:
                result = e
            current, peak = tracemalloc.get_traced_memory()
            duration = time.perf_counter() - start
            tracemalloc.stop()

            print(f"[PROFILE] {func.__name__}() took {duration:.3f}s, "
                        f"memory: {current/1024:.1f} KB, peak: {peak/1024:.1f} KB")
            return result
        return sync_wrapper