
from django.urls import path
from .views import *

urlpatterns = [
    path('', landing, name='landing'),
    path('signup/', signup, name='signup'),
    path('login/', user_login, name='user_login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', user_logout, name='user_logout'),
]
