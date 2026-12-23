from django.db import models

# ORM technique : each new object of class is consider as row of the database table , automatically model class converted into table of database and each attributes is convert into the cols of the table  

class Student(models.Model):
    sId = models.IntegerField(primary_key=True)
    sName = models.CharField(max_length=100)
    sEmail = models.EmailField(unique=True,default="MissingEmail")