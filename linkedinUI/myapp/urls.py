from django.urls import path
from . import views

urlpatterns = [
    path('', views.page1_view, name='home'),  # empty path for root
    path('page1/', views.page1_view, name='page1'),
]