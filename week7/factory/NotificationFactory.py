from  MailNotification import MailNotification
from  SmsNotification import SmsNotification
from  NotificationAbstract import NotificationAbstract


class NotificationFactory:
    def __init__(self):
        pass

    @staticmethod
    def create_product(infoType:str,content:str)->NotificationAbstract:
        match infoType.lower():
            case "mail":
                return MailNotification(content)
            case "sms":
                return SmsNotification(content)
            case _:
                raise ValueError("Invalid infoType")   
        


if __name__ == "__main__":
    #Factory
    notificationAbstract=NotificationFactory.create_product("sms","I am factory test")
    notificationAbstract.sendMessage()


    # none -factory--Mail
    notificationAbstract=MailNotification("I am test")
    notificationAbstract.sendMessage();


    # none -factory--Sms
    notificationAbstract=SmsNotification("I am test")
    notificationAbstract.sendMessage();
