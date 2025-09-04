from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_booking, name="create_booking"),
    path("success/", views.booking_success, name="booking_success"),
    path("my-bookings/", views.my_bookings, name="my_bookings"),
    path("cancel/<int:booking_id>/", views.cancel_booking, name="cancel_booking"),
    path("admin/bookings/", views.admin_bookings_list, name="admin_bookings_list"),  # admin view
    path("admin/bookings/<int:booking_id>/update/<str:status>/", views.update_booking_status, name="update_booking_status"),
    path("admin/bookings/export/", views.export_bookings_csv, name="export_bookings_csv"),
    path("admin/bookings/bulk-update/", views.bulk_update_bookings, name="bulk_update_bookings"),
    path("admin/bookings/update/<int:booking_id>/", views.update_booking_status_quick, name="update_booking_status_quick"),
]
