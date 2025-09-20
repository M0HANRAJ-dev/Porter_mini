
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('booking/', views.booking, name="booking"),
    path('confirm/<int:booking_id>/', views.confirm, name="confirm"),
    path('history/', views.history, name="history"),
    path('profile/', views.profile, name="profile"),
    path('inbox/', views.inbox, name="inbox"),
    path('support/', views.support, name="support"),
    path('settings/', views.settings, name="settings"),
    path('porter-details/', views.porter_details, name="porter_details"),
    path('luggage/', views.luggage, name="luggage"),
    path('deliveries/', views.deliveries, name="deliveries"),
    path('moving-help/', views.moving_help, name="moving_help"),
    path('groceries/', views.groceries, name="groceries"),
    path('furniture/', views.furniture, name="furniture"),
    path('event-setup/', views.event_setup, name="event_setup"),
    path('yard-work/', views.yard_work, name="yard_work"),
    path('junk-removal/', views.junk_removal, name="junk_removal"),
]
