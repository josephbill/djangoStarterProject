### To create a django project 
django-admin startproject <nameofapplication>
django startproject <nameofapplication>
Incase no module error appears 
simply add python -m .........

### how to run a django project 
python manage.py runserver

### DJANGO PROJECT FILES 
1. manage.py :: command line utility allowing us to access 
the django project : entry file 
2. myfirstDjangoProject/ : this directory is the actual python django project 
3. __init__.py : this is an empty file that indicates above 
directory is a python project
4. asgi.py :  an entry file for ASGI compatible web servers
to serve your project 
5. wsgi.py :  an entry file for WSGI compatible web servers
to serve your project
6. settings.py : settings/configuration file for the django
project 
7. urls.py : these url declarations that map to our django app. 

Example (Picture whatsapp as a django project )
WHatsapp Project(urls.py : configure all apps url for access purposes) 
          - chat (app/url/route)
          - status (app/url/route)
          - calls (app/url/route)
          - admin (app/url/route) - control content on the django project 

Whatsapp.com/calls

myFirstDjangoProject 
          - blog (app/url/route)

### HOW TO CREATE AN APP INSIDE A DJANGO PROJECT
python manage.py startapp <nameoftheapp>

### DJANGO APP FILES 
1. migrations/ : database migration files (empty initially)
2. __init__.py : indicates the app is a python application 
3. admin.py : used to register models for the django admin panel 
4. apps.py : contains the app configurations 
5. models.py : defines the database models (tables/schemas)
6. tests.py : contains test cases for the app 
7. views.py : handle request-response logic (functional/controller)
8. urls.py (manually created on app level) : define url patterns 
for the app

### MVT - Model : data :  views : actions for dataset  ::  Templates :: Interface 

## Run migrations 
1. Activate the app -> project/settings.py : Installed_apps => add your app name.
2. python manage.py makemigrations -> create the schema to be exported to the database engine:MySQL,SQLITE 
3. python manage.py migrate -> to export 

## Create A super admin (super user)
1. python manage.py createsuperuser => cli based interface , username and password 
2. run the project 
3. For any model created you can be able to manage that data 
baseurl/admin
4. Register the models that will be managed by the admin.
   app package folder -> admin.py

### Templates : -> client facing elements creation -> HTML , CSS  -> Utilize data from backend 
## JINJATEMPLATING : 
html mixed with some python coding 
1. View action to render the html 
2. Then send data via that action 
3. Create the templates package which will host the html pages 
