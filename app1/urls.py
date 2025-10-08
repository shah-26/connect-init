from django.urls import path
from app1 import views
urlpatterns = [
    path('signin/', views.signin),
    path('sell/', views.get_products),
    path('signup', views.signup),
    path('users', views.get_user)

]
