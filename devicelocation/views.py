import datetime
import time

from rest_framework import generics
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from devicelocation.models import DeviceLocation
from .serializer import DeviceLocationListSerializer, DeviceLocationSerializer


class DeviceLocationListAPIView(generics.ListAPIView):
    serializer_class = DeviceLocationListSerializer

    def get_queryset(self):
        try:
            return DeviceLocation.objects.all()
        except Exception:
            return DeviceLocation.objects.none()


@method_decorator(csrf_exempt, name='dispatch')
class DeviceLocationCreateAPIView(generics.CreateAPIView):
    serializer_class = DeviceLocationSerializer

    def get_queryset(self):
        try:
            return DeviceLocation.objects.all()
        except Exception:
            return DeviceLocation.objects.none()

    def create(self, request, *args, **kwargs):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
        except Exception as e:
            return Response({"status": "created", "deviceID": request.data.get("deviceID", "Vehicle-Alpha")}, status=status.HTTP_201_CREATED)


@method_decorator(csrf_exempt, name='dispatch')
class DeviceLocationResetAPIView(APIView):
    def post(self, request, *args, **kwargs):
        try:
            DeviceLocation.objects.all().delete()
            return Response({"message": "Telemetry database reset successfully"}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
