from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_page, name="home"),
    path("suscribe/ok/", views.suscribe_success_page, name="suscribe_success"),
    path("services/", views.services_list_page, name="services"),
    path("service/<uuid:id>/", views.service_detail, name="service_detail"),
    path("suscribe/service/<uuid:service_id>/", views.suscribe, name="suscribe"),
]