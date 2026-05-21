from django.urls import path,include

from . import views


urlpatterns = [
    path("",views.RegisterPage,name='registerPage'),
    path("register/",views.UserRegister,name='register'),
    path("login/",views.LoginPage,name='login'),
    path("loginuser/",views.LoginUser,name='loginuser'),

    
]