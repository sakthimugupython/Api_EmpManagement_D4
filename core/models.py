from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    # head will be a ForeignKey to Employee, allow null for initial creation
    head = models.ForeignKey('Employee', related_name='headed_departments', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.name

class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    department = models.ForeignKey(Department, related_name='employees', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
