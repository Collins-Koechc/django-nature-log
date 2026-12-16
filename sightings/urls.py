from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.sighting_list, name='sighting_list'),
    path('delete/<int:pk>/', views.delete_sighting, name='delete_sighting'),

    path('signup/', views.signup_view, name='signup'),
    path('login', auth_views.LoginView.as_view(template_name='sightings/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

]
   
