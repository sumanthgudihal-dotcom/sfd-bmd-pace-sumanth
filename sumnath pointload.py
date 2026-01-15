class PointLoad:
    def __init__(self, magnitude, position):
        self.P = magnitude      
        self.x = position       

    def moment_about(self, point):
        return self.P * (self.x - point)
