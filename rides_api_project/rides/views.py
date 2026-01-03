from django.shortcuts import render

from rest_framework import viewsets, status

from rest_framework.decorators import action

from rest_framework.response import Response

from .models import Ride

from .serializers import RideSerializer

class RideViewSet(viewsets.ModelViewSet):

    queryset = Ride.objects.all()

    serializer_class = RideSerializer

    @action(detail=True, methods=['patch'])

    def change_status(self, request, pk=None):

        ride = self.get_object()

        status_value = request.data.get('status')

        if status_value not in dict(Ride.STATUS_CHOICES):

            return Response({"error": "Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        
        ride.status = status_value

        ride.save()

        return Response({"message": f"Ride status updated to {ride.status}"})
    

    @action(detail=True, methods=['patch'])

    def update_location(self, request, pk=None):

        ride = self.get_object()

        lat = request.data.get('current_lat')

        lng = request.data.get('current_lng')

        if lat is not None and lng is not None:

            ride.current_lat = lat

            ride.current_lng = lng

            ride.save()

            return Response({"message": "Location updated"})
        
        return Response({"error": "Missing lat/lng"}, status=status.HTTP_400_BAD_REQUEST)

