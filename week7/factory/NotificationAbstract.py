from abc import ABC, abstractmethod
class NotificationAbstract(ABC):
    @abstractmethod
    def sendMessage(content:str):
        pass