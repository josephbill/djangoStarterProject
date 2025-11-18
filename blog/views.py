from django.shortcuts import render
from django.http import HttpResponse
from .models import Post
# Create your views here.
# create views as simple functions 
def home(request):  # request is simply a parameter that caters for the action to be handled : default is get
    # ORM methods to query my database model 
    # querying for the post records 
    # Object Relational Mapper (OOP classes as database tables , rows as objects , columns atributes)
    # ORM simply abstract sql commands as methods 
    # objects.all() : selects all records from a specific table 
    posts = Post.objects.all()
    # render the html to showcase the posts or send  a httpresponse 
    return render(request, "home.html", {"posts" : posts})

