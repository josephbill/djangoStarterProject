from django.urls import path
from . import views

## register our view actions as routes 
urlpatterns = [
    # root route 
    path("", views.home, name="home"),
    #add more routes 
]

## we register the apps route to the main project routes 

# http://127.0.0.1:8000/  : base url 
# the base url has a default route : blank route : root route : ""
# google.com/
# search bar 