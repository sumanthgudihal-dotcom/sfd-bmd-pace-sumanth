class UDL:
    def __init__(self, intensity, start, end):
        self.w = intensity   
        self.a = start         
        self.b = end     

    def equivalent_load(self):
        P = self.w * (self.b - self.a)
        x = (self.a + self.b) / 2
        return P, x
