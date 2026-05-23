class HashTable():
    def __init__(self):
        self.collection = {}
    
    def hash(self, string: str):
        return sum(ord(char) for char in string)

    def add(self, key, value):
        key_hashed = self.hash(key)

        if key_hashed not in self.collection:
            self.collection[key_hashed] = {}

        self.collection[key_hashed][key] = value

    def remove(self, key):
        key_hashed = self.hash(key)
        
        if key_hashed in self.collection and key in self.collection[key_hashed]:
            del self.collection[key_hashed][key]
    
    def lookup(self, key):
        key_hashed = self.hash(key)
        if key_hashed in self.collection and key in self.collection[key_hashed]:
            return self.collection[key_hashed][key]
        else:
            return None
