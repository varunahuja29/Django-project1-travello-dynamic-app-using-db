Build Django apps named Calc and Travello.
Calc is a basic addition app accepting inputs from user and displaying results back.
Travello is a travel website built using static images and content. Base start up is from the free travello app, which is customized further using Django framework and capabilities.

The base Django project was setup with name project1 and further apps were created such as calc and travello. All parent app settings and files are stored in project1 folder.

YouTube Video/Playlist for reference: https://www.youtube.com/watch?v=SIyxjRJ8VNY&list=PLsyeobzWxl7r2ukVgTqIQcl-1T0C2mzau&index=2

#HOW TO RUN THE APP
1. Clone the git repo in a folder using command: https://github.com/varunahuja29/Django-project1-travello-static-app.git

2. Create virtual environment for execution:
    1. Create a new virtual environment: python -m venv venv1
    2. Activate the environment: venv1/Scripts/activate
        If activate environment command does not work in powershell, run this first: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
    3. Install requirements.txt: pip install -r requirements.txt
    4. List all packages: pip list

3. Run the app using command: python manage.py runserver

4. Navigate to IP address provided by server start up, mostly is http://127.0.0.1:8000/
   The root URL routes to Calc app displaying results in 2 ways - using get and post operations.

5. Navigate to Travello app - http://127.0.0.1:8000/travello

6. Navigate to default admin console - http://127.0.0.1:8000/admin
    If by any chance the admin site does not work the perform below:
    1. Stop the server
    2. Execute command: python manage.py migrate
    3. Run server again: python manage.py runserver

7. Explore features:
    1. Register
    2. Login
    3. Logout
    4. Popular destinations are shown for only logged in user.
    Maine is the only detination for which a destinations page is created, named maine.html, to display when user clicks on the Maine destination link.
_______________________________________________________________________

#Django commads used during building the app:
1. Create new app: python manage.py startapp travello
2. Run the server: python manage.py runserver
3. Collect static files: python manage.py collectstatic
4. Create migration file for converting class into db table: python manage.py makemigrations
5. Do the actual migration: python manage.py sqlmigrate travello 0001.
	Here 0001 is the migration file number created in the migrations folder.
6. To view all commands provided by manage.py: python manage.py help
7. Create super user to use Django admin console : python manage.py createsuperuser