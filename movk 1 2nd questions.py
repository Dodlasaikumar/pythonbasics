from abc import ABC, abstractmethod
class UserBase(ABC):
    @abstractmethod
    def get_role(self):
        pass
