from django.db import models

# Create your models here.
class StudentRecord(models.Model):
    Student_Id = models.CharField(max_length=20, unique=True)
    Full_Name = models.CharField(max_length=100)
    Course = models.CharField(max_length=100)
    Year_Level = models.IntegerField()
    Date_Registered = models.DateField()


    def __str__(self):
        return f"{self.Student_Id}"