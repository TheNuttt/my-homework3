class Timer:
    def __init__(self, seconds: int):
        self._seconds = seconds

    def _tick(self) -> None:    
        if self._seconds > 0:
            self._seconds -= 1

    def _remaining(self) -> int:
        return self._seconds

t = Timer(10)            
t._tick()
print(t._remaining())