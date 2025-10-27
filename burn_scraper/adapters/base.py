from abc import ABC, abstractmethod

class BaseAdapter(ABC):
    @abstractmethod
    def match(self, coin: dict) -> bool:
        ...

    @abstractmethod
    def describe(self, coin: dict) -> dict:
        ...

def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None
