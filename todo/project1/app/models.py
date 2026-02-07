from django.db import models

class CaloriesTracker(models.Model):
    food_name = models.CharField(max_length=100)
    food_calories = models.IntegerField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    def __str__(self):
        return self.food_name
