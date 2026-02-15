from .provider_a import ProviderA
from .provider_b import ProviderB


class ProviderManager:
    def __init__(self):
        self.providers = [ProviderA(), ProviderB()]
        self.index = 0

    def current(self):
        return self.providers[self.index]

    def switch(self):
        self.index = (self.index + 1) % len(self.providers)
        return self.current()
