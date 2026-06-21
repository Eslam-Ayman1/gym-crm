from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Members
    path('members/', views.member_list, name='members'),
    path('members/add/', views.member_create, name='member_add'),
    path('members/edit/<int:pk>/', views.member_update, name='member_edit'),
    path('members/delete/<int:pk>/', views.member_delete, name='member_delete'),

    # Plans
    path('plans/', views.plan_list, name='plans'),
    path('plans/add/', views.plan_create, name='plan_add'),
    path('plans/edit/<int:pk>/', views.plan_update, name='plan_edit'),
    path('plans/delete/<int:pk>/', views.plan_delete, name='plan_delete'),

    # Subscriptions
    path('subscriptions/', views.subscription_list, name='subscriptions'),
    path('subscriptions/add/', views.subscription_create, name='subscription_add'),
    path('subscriptions/edit/<int:pk>/', views.subscription_update, name='subscription_edit'),
    path('subscriptions/delete/<int:pk>/', views.subscription_delete, name='subscription_delete'),
]