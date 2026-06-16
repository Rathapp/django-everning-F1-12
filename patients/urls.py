from django.urls import path
from . import views

urlpatterns = [
    path('', views.loginUser,name="login"),
    path('logout/',views.logoutuser,name="logout"),
    path('home/', views.home,name="home"),
    path('about/', views.updatepatient,name="about"),
    path('register/', views.register,name="register"),
    path('delpaitent/<int:id>',views.delpatient,name="delpatient"),
    path('about/<int:id>',views.updatepatient,name="updatepatient")
]