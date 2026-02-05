
cache = {}

def get_cached_flight(key):
    return cache.get(key)

def set_cached_flight(key, data):
    cache[key] = data
