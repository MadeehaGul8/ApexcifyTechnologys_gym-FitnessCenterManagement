from django.db import models
from django.conf import settings

class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)
    image = models.URLField(default="https://i.pravatar.cc/150")

    def __str__(self):
        return self.name

class FitnessClass(models.Model):
    name = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    trainer_name = models.CharField(max_length=100, default='Assigned Trainer')
    level = models.CharField(max_length=50, default='All Levels')
    capacity = models.CharField(max_length=20, default='0/20')

    def __str__(self):
        return f"{self.name} at {self.start_time}"

class Enrollment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'fitness_class')
