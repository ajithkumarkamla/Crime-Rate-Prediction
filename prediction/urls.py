from django.urls import path
from . import views, views_tool

urlpatterns = [
    path('api/hotspots/', views.get_hotspots, name='get_hotspots'),
    path('api/predict/', views.predict_api, name='predict_api'),
    path('tool/', views_tool.predict_tool, name='predict_tool'),
]
