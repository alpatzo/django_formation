1/ install django without any version
2/ create a project with django-admin startproject name_project
3/ open with vscode 
4/ python manage.py startapp name_app & config mysql with our project by using 
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'mydatabase',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
5/ create moodel
6/ add the app in install_apps in seetings.py
7/ python manage.py makemigrations
8/ python manage.py migrate
9/ if we have a error of mariadb then pip uninstall django and pip install "Django<4.2" and install after pip install "djangorestframework<3.15"
10/ then python manage.py makemigrations & python manage.py migrate
11/ now we can see the table in our database