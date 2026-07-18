"""
URL routing for the Event Management Platform REST API.
20 CRUD APIs (5 modules x 4) + auth + dashboards + categories.
"""
from django.contrib import admin
from django.urls import path
from api import views

urlpatterns = [
    path("admin/", admin.site.urls),

    # Module 1 - User Management
    path("users/add/", views.user_add, name="user_add"),
    path("users/", views.user_list, name="user_list"),
    path("users/update/<int:pk>/", views.user_update, name="user_update"),
    path("users/delete/<int:pk>/", views.user_delete, name="user_delete"),
    path("users/login/", views.user_login, name="user_login"),

    # Module 2 - Event Management
    path("events/add/", views.event_add, name="event_add"),
    path("events/", views.event_list, name="event_list"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("events/update/<int:pk>/", views.event_update, name="event_update"),
    path("events/delete/<int:pk>/", views.event_delete, name="event_delete"),
    path("events/categories/", views.event_categories, name="event_categories"),

    # Module 3 - Venue Management
    path("venues/add/", views.venue_add, name="venue_add"),
    path("venues/", views.venue_list, name="venue_list"),
    path("venues/update/<int:pk>/", views.venue_update, name="venue_update"),
    path("venues/delete/<int:pk>/", views.venue_delete, name="venue_delete"),

    # Module 4 - Ticket Booking Management
    path("bookings/add/", views.booking_add, name="booking_add"),
    path("bookings/", views.booking_list, name="booking_list"),
    path("bookings/update/<int:pk>/", views.booking_update, name="booking_update"),
    path("bookings/delete/<int:pk>/", views.booking_delete, name="booking_delete"),

    # Module 5 - Payment Management
    path("payments/add/", views.payment_add, name="payment_add"),
    path("payments/", views.payment_list, name="payment_list"),
    path("payments/update/<int:pk>/", views.payment_update, name="payment_update"),
    path("payments/delete/<int:pk>/", views.payment_delete, name="payment_delete"),

    # Dashboards
    path("dashboard/user/", views.dashboard_user, name="dashboard_user"),
    path("dashboard/organizer/", views.dashboard_organizer, name="dashboard_organizer"),
    path("dashboard/admin/", views.dashboard_admin, name="dashboard_admin"),
]
