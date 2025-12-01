from django.db import models

class Task(models.Model):
    id=models.AutoField(primary_key=True)
    title=models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    starttime=models.TimeField()
    finishtime=models.TimeField()
    date=models.DateField(auto_now_add=True)

    def __str__(self):
      return self.title