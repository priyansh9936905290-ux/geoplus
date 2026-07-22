import datetime
import time

from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from devicelocation.models import DeviceLocation
from .serializer import DeviceLocationListSerializer, DeviceLocationSerializer


class DeviceLocationListAPIView(generics.ListAPIView):
    queryset = DeviceLocation.objects.all()
    serializer_class = DeviceLocationListSerializer


@method_decorator(csrf_exempt, name='dispatch')
class DeviceLocationCreateAPIView(generics.CreateAPIView):
    queryset = DeviceLocation.objects.all()
    serializer_class = DeviceLocationSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED,
                        headers=headers)
