from django.urls import path

from . import views

urlpatterns = [
    path("api/", views.QuoteAPIView.as_view()),
    path("", views.QuoteView.as_view()),
]
