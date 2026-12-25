from django.db import models

# ORM technique : each new object of class is consider as row of the database table , automatically model class converted into table of database and each attributes is convert into the cols of the table  

class Student(models.Model):
    sId = models.IntegerField(primary_key=True)
    sName = models.CharField(max_length=100)
    sEmail = models.EmailField(unique=True,default="MissingEmail")
    
# CharField ,TextField 
# Integer Field 
# boolean field 
# datetime field 
# image field
# file field 


# relationship fields are used when the models are related each other , it allow to present one to one or one to many and many to many relationship in database 

# Foriegn key : Many to one relationship
# OneToOne Field 
# many to many field 

# models for perform authentication and authrization

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()

class Order(models.Model):
    order_date = models.DateField()
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)
    
# on_elete = models.CASCADE ensures that if an Customer is delted , then it delete automatically thier all orders 