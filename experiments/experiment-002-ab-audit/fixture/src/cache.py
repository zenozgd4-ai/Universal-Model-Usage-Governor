cache = {}

def get(key, loader):
    if key not in cache:
        cache[key] = loader(key)
    return cache[key]
