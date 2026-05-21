from django.shortcuts import render,redirect

# Create your views here.

from .models import * 


# view for register page

def RegisterPage(request):
    return render(request,'app/register.html')



# view for user register

def UserRegister(request):
    if request.method=='POST':
        
        fname=request.POST['fname']
        lname=request.POST['lname']
        email=request.POST['email']
        contact=request.POST['contact']
        password=request.POST['password']
        cpassword=request.POST['cpassword']

        # first we will validate that user already exist
        user=User.objects.filter(Email=email)
        if user:
            message="User Already Exit? "
            return render(request,'app/register.html',{'msg':message})
        else:
            if password==cpassword:
                newuser=User.objects.create(Firstname=fname,Lastname=lname,Email=email,Contact=contact,Password=password)
                message="user Register SuccesFully"
                return render(request,'app/login.html',{'msg':message})
            else:
                message="Password and Conform Password Does not Match?"
                return render(request,'app/register.html',{'msg':message})





# login View

def LoginPage(request):
    return render(request,'app/login.html')

# login user

def LoginUser(request):
    if request.method=='POST':
        email=request.POST['email']
        password=request.POST['password']


        # cheacking the email id with database
        user=User.objects.get(Email=email)
        if user:
            if user.Password==password:

                # we are gettion user data in session
                request.session['Firstname']=user.Firstname
                request.session['Lastname']=user.Lastname
                request.session['Email']=user.Email
                request.session['Contact']=user.Contact
                return render(request,'app/home.html')
            else:
                message='Password Does not match'
                return render(request,'app/login.html',{'msg':message})
        else:
            message='User Does not Exit'
            return render(request,'aap/register.html',{'msg':message})



