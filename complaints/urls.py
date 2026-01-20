from django.urls import path
from . import views

urlpatterns = [
    path('file/', views.file_complaint, name='file_complaint'),
    path('dashboard/', views.citizen_dashboard, name='citizen_dashboard'),
    path('police-dashboard/', views.police_dashboard, name='police_dashboard'),
    path('update-status/<int:pk>/', views.update_status, name='update_status'),
    path('notifications/', views.notifications_view, name='notifications'),
]
