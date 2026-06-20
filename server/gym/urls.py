from django.urls import path
from .views import FitnessClassListView, EnrollClassView

urlpatterns = [
    path('classes/', FitnessClassListView.as_view(), name='class-list'),
    path('classes/<int:pk>/enroll/', EnrollClassView.as_view(), name='class-enroll'),
]
