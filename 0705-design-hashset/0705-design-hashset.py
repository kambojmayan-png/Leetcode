class MyHashSet(object):

    def __init__(self):
        self.hashset = []

    def add(self, key):
        if key not in self.hashset:
            self.hashset.append(key)
        

    def remove(self, key):
        if key in self.hashset:
            self.hashset.remove(key)
        
        

    def contains(self, key):
        if key in self.hashset:
            return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)