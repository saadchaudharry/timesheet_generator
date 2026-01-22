from django.urls import path
from .views import HomeView, SuccessView, DownloadView, GetValidUsersView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('success/', SuccessView.as_view(), name='success'),
    path('download/', DownloadView.as_view(), name='download_csv'),
    path('get-valid-users/', GetValidUsersView.as_view(), name='get_valid_users'),
]
