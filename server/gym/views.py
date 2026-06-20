from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Trainer, FitnessClass, Enrollment
from .serializers import TrainerSerializer, FitnessClassSerializer

class FitnessClassListView(generics.ListAPIView):
    queryset = FitnessClass.objects.all().order_by('start_time')
    serializer_class = FitnessClassSerializer
    permission_classes = [permissions.IsAuthenticated]

class EnrollClassView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            fitness_class = FitnessClass.objects.get(pk=pk)
            Enrollment.objects.create(user=request.user, fitness_class=fitness_class)
            return Response({"message": "Enrolled successfully"}, status=status.HTTP_201_CREATED)
        except FitnessClass.DoesNotExist:
            return Response({"error": "Class not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
