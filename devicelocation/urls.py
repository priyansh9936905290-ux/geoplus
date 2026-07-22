from django.urls import re_path as url
from devicelocation import views as device_views


urlpatterns = [
    url(r'^$', device_views.DeviceLocationListAPIView.as_view(), name='location-list'),
    url(r'^location/$', device_views.DeviceLocationCreateAPIView.as_view(), name='location-create'),
    url(r'^reset/$', device_views.DeviceLocationResetAPIView.as_view(), name='location-reset'),
]
