from django.urls import path
from . import views

urlpatterns = [
    path('', views.session_list, name='session_list'),
    path('options/<int:session_id>/', views.ticket_options, name='ticket_options'),
    path('group/', views.group_details, name='group_details'),
    path('payment/', views.payment, name='payment'),
    path('confirmation/<int:booking_id>/', views.confirmation, name='confirmation'),
]
