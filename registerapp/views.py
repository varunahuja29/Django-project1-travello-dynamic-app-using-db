from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from django.contrib import messages

# Create your views here.
def registerFun(request):
    # Check is the call to this function is after submitting the registeration form from register.html with method=POST
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1==password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username taken')    # Send the message back to the html page
                return redirect("register")    # stay on the registeration page
        else:

        # Call the Django inbuilt model to register the user
            user = User.objects.create_user(first_name=first_name,
                                            last_name=last_name,
                                            username=username,
                                            email=email,
                                            password=password1)
            
            return redirect('/travello')    # Send back to the travello home page
    # Return registration page if its something else, will work for GET
    else:
        return render(request, "register.html")
    
def loginFun(request):
    # To handle login after user submits the form by entering username and password,
    # The request is redirected to this same function but as POST method.
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/travello')    # Send back to the travello home page
        else:
            messages.info('User does not exist')
            return redirect('/login')
    else:
        # To handle get request when user clicks on the Login link from the home page.
        return render(request, 'login.html')
    
def logoutFun(request):
    auth.logout(request)
    return redirect('/travello')    # Send back to the travello home page