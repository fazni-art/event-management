from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from django.shortcuts import render
from . models import*
from . serializers import*
from rest_framework.response import Response
# Create your views here.
@api_view(['POST'])
def create_event(request):
    serializer = EventSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(created_by=request.user)
        return Response({"message": "Event created, waiting for approval"})
    return Response(serializer.errors)

@api_view(['GET'])
def list_events(request):
    date = request.GET.get('date')
    location = request.GET.get('location')

    events = Event.objects.filter(approved=True)

    if date:
        events = events.filter(date=date)
    if location:
        events = events.filter(location__icontains=location)

    serializer = EventSerializer(events, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def register_event(request, event_id):
    event = Event.objects.get(id=event_id)

    if not event.approved:
        return Response({"error": "Event not approved"})

    total_registered = EventRegistration.objects.filter(event=event).count()

    if total_registered >= event.capacity:
        return Response({"error": "Event is full"})

    EventRegistration.objects.create(
        user=request.user,
        event=event
    )

    return Response({"message": "Successfully registered"})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def cancel_registration(request, event_id):
    EventRegistration.objects.filter(
        user=request.user,
        event_id=event_id
    ).delete()

    return Response({"message": "Registration cancelled"})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def approve_event(request, event_id):
    if request.user.profile.role != 'admin':
        return Response({"error": "Admin access only"})

    event = Event.objects.get(id=event_id)
    event.approved = True
    event.save()

    return Response({"message": "Event approved"})
