from django.urls import path

from . import views

urlpatterns = [
    # Day 2
    path('display_message/', views.display_message, name='display_message'),
    path('about/', views.about, name='about'),
    # Day 3 and 4
    path('home/', views.home, name='home'),
    path('date/', views.date, name='date'),
    path('calculator/', views.calculator, name='calculator'),
    # Day 5
    path('ifdemo/', views.ifdemo, name='ifdemo'),
    path('fordemo/', views.fordemo, name='fordemo'),
    # Day 6
    path('userdata/', views.user_Data, name='userdata'),
    path('userdata2/', views.userData2, name='userdata2'),
    # Day 7
    path('load_users/', views.Load_users, name='load_users'),
    # Day 9
    path('static_demo/', views.static_function, name='static_demo'),
    # Day 13
    path('display_products/', views.display_products, name='display_products'),
]
