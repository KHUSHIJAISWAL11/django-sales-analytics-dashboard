from django.urls import path
from .views import upload_file, dashboard, refresh_data

urlpatterns = [
    path('', upload_file, name='upload'),           # http://127.0.0.1:8000/
    path('dashboard/', dashboard, name='dashboard'),
    path('refresh-data/', refresh_data, name='refresh_data'),
]
