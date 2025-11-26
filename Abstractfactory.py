from abc import ABC, abstractmethod

class BaseMotor(ABC):
    @abstractmethod
    def start(self):  # ← Абстрактный метод С реализацией (pass)
        pass          # Это корректно!

class DVSMotor(BaseMotor):
    def start(self):  # ← Конкретная реализация
        print('motor is start')

class EngineFactory(ABC):
    @abstractmethod
    def create_engine(self):  # ← Абстрактный метод
        pass

class DVSMotorFactory(EngineFactory):
    @staticmethod
    def create_engine():  # ← Конкретная реализация
        return DVSMotor()

# Использование
motor = DVSMotorFactory.create_engine()

motor.start()  # Выведет: motor is start