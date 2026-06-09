class MyVector:
    def __init__(self, params):
        self.params = params
    def get_vector(self):
        return self.params
          
    def __add__(self,other):
        a = []
        if len(self.params) == len(other.params):
            ziped = zip(self.params, other.params)
            for param in ziped:
                a.append(param[0] + param[1])
            return MyVector(a) 
          
        return None
     
    def __sub__(self, other):
        a = []
        if len(self.params) == len(other.params):
            ziped = zip(self.params, other.params)
            for param in ziped:
                a.append(param[0] - param[1])
            return MyVector(a) 
          
        return None