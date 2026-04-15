class Rower:
    def __init__(self, Rid:str, Rtype:str, hours:int, cost:float):
        self.__id = Rid

        self.__type = Rtype

        if int(hours) < 0: raise ValueError("Ilość godzin nie może być ujemna!")
        self.__hours = int(hours)

        if float(cost) < 0: raise ValueError("Stawka nie może być ujemna!")
        self.__cost = float(cost)

    @property
    def price(self):
        return round(self.__hours*self.__cost, 2)
    
    @property
    def id(self):
        return self.__id
    
    @property
    def type(self):
        return self.__type
    
    @property
    def hours(self):
        return self.__hours
    
    @hours.setter
    def hours(self, hours:int):
        if hours < 0: raise ValueError("Ilość godzin nie może być ujemna!")

        self.__hours = hours

    @property
    def available(self):
        return (self.__hours == 0)
    
    @property
    def cost(self):
        return self.__cost

    def toString(self):
        return f"ID: {self.__id} | Typ: {self.__type} | Godziny: {self.__hours} | Stawka: {self.__cost} zł | Dostępny: {'tak' if self.__hours == 0 else 'nie'}"
    
    def toFile(self):
        return f"{self.__id};{self.__type};{self.__hours};{self.__cost};{'tak' if self.__hours == 0 else 'nie'}"



