class MyHashMap(object):

    def __init__(self):
        self.myhashmap = [-1] * 1000001

    def put(self, key, value):
        self.myhashmap[key] = value
        

    def get(self, key):
        if self.myhashmap[key] != -1:
            return self.myhashmap[key]
        else:
            return -1
        

    def remove(self, key):
        self.myhashmap[key] = -1
        return None
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)