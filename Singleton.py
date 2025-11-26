
from re import S


class Singleton:
    instance=None
    def __new__(cls):
        if Singleton.instance is None:
            Singleton.instance = super().__new__(cls)
            Singleton.work(Singleton.instance)
        return Singleton.instance
    def work(self):
        print('выполенение работы')
if __name__=='__main__':
    first=Singleton()
    print(first)
    second = Singleton()
    print(second)
    print(first is second)