from django.urls import include, path

from event_app import views

urlpatterns = [
    path('event/create',views.create_event,name='create_event'),
    path('event/',views.list_events,name='list_event'),
    path('events/<int:event_id>/register/', views.register_event, name='register_event'),
    path('events/<int:event_id>/cancel/', views.register_event, name='cancel_event'),
    path('events/<int:event_id>/approve/', views.register_event, name='approve_event'),

]