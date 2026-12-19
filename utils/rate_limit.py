import time


class LoginLimiter:
    """محدودیت تلاش ناموفق ورود؛ داده در حافظه است و با ریستارت ربات پاک می‌شود."""

    def __init__(self, max_attempts=5, block_seconds=900):
        self.max_attempts = max_attempts
        self.block_seconds = block_seconds
        self.failed = {}  # کلید -> زمان تلاش‌های ناموفق

    def recent_fails(self, key):
        now = time.time()
        times = [t for t in self.failed.get(key, []) if now - t < self.block_seconds]
        self.failed[key] = times
        return times

    def is_blocked(self, key) -> bool:
        return len(self.recent_fails(key)) >= self.max_attempts

    def add_fail(self, key):
        self.recent_fails(key).append(time.time())

    def reset(self, key):
        self.failed.pop(key, None)
