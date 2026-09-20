from django.conf.urls.static import static
from django.urls import path

from . import views
from django.conf import settings

    
urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("properties/", views.properties, name="properties"),
    path("find-properties/", views.find_properties, name="find_properties"),
    path("contact/", views.contact, name="contact"),
    path("listing/<int:pk>/", views.listing_detail, name="listing_detail"),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )