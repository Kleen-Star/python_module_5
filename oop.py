class SmartPhone:
    def __init__(self, type, model):
        self._type = type
        self.model = model

    def ring(self):
        return f"{self.model} Phone is ringing..."
    
    def set_model(self, model):
        self.model = model

    
class Iphone(SmartPhone):
    def __init__(self, type, model):
        super().__init__(type, model)

    def ring(self):
        return f"Iphone {self._type} {self.model} is ringing..."
    
class Android(SmartPhone):
    def __init__(self, type, model):
        super().__init__(type, model)

    def ring(self):
        return f"Android {self._type} {self.model} is ringing..."
    
p1 = SmartPhone("satellite phone", "sat-com")
p2 = Iphone("XR", "128GB")
p3 = Android("Tecno", "Spark")

phones = [p1, p2, p3]

for phone in phones:
    print(phone.ring())
