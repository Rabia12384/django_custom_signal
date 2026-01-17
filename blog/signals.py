from django.dispatch import Signal,receiver

# creating signal
notification=Signal()

#receiver function
@receiver(notification)
def shows_notification(sender,**kwargs):
    print("-----------")
    print("notification signal")
    print("sender:",sender)
    print("Kwargs:",kwargs)
