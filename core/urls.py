from django.urls import path
from .views import HomeView, SuccessView, DownloadView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('success/', SuccessView.as_view(), name='success'),
    path('download/', DownloadView.as_view(), name='download_csv'),
]
