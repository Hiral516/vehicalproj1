

from django.urls import path
from . import views

urlpatterns = [
    path('vehicles/', views.vehicle_list, name='vehicle_list'),
    path('vehicles/<int:id>/', views.vehicle_delete, name='vehicle_delete'),
     path(
        'appointments/',
        views.create_appointment,
        name='create_appointment'
    ),
]