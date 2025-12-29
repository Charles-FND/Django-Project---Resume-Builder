from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('resume/create/', views.resume_form, name='resume_create'),
    path('resume/<int:resume_id>/edit/', views.resume_form, name='resume_edit'),
    path('resume/<int:resume_id>/', views.resume_preview, name='resume_preview'),
    path('resume/<int:resume_id>/pdf/', views.resume_pdf, name='resume_pdf'),
]
