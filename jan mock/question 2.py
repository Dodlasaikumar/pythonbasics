from abc import ABC, abstractmethod
@abstractmethod
class Notification:
    @abstractmethod
    def send(self):
        pass
class EmailNotification:
    def send(self):
        print("you got a EmailNotification")
class SMSNotification:
    def send(self):
        print("you got a SMSNotification")
class PushNotification:
    def send(self):
        print("you push Notification")
e1=EmailNotification()
e2=SMSNotification()
e3=PushNotification()
l=(e1,e2,e3)
for i in l:
    i.send()
