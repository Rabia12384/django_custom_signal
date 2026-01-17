from django.shortcuts import HttpResponse
from blog import signals

# Create your views here.
def home(request):
    signals.notification.send(sender=None,request=request,users=["geekys","shows"])
    return HttpResponse ("This is home page") 
