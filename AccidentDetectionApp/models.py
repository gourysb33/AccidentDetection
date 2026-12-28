from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username = models.CharField(max_length=30, null=True, blank=True)
    password = models.CharField(max_length=30, null=True, blank=True)
    usertype = models.CharField(max_length=30, null=True, blank=True)

class UserTable(models.Model):
    name = models.CharField(max_length=30, null=True, blank=True)
    age = models.CharField(max_length=30, null=True, blank=True)
    gender = models.CharField(max_length=30, null=True, blank=True)
    address = models.CharField(max_length=30, null=True, blank=True)
    email = models.CharField(max_length=30, null=True, blank=True)
    phone = models.BigIntegerField( null=True, blank=True)    
    LOGIN = models.ForeignKey(LoginTable,on_delete=models.CASCADE)

class LocationTable(models.Model):
    vehicleid = models.BigIntegerField( null=True, blank=True) 
    latitude = models.FloatField(null=True,blank=True)
    longitude = models.FloatField(null=True,blank=True)
    status = models.CharField(max_length=30, null=True, blank=True)
    datetime =  models.DateField(null=True, blank=True)
    


class VehicleTable(models.Model):
    userId = models.ForeignKey(UserTable,on_delete=models.CASCADE)
    vehicleNumber = models.CharField(max_length=30, null=True, blank=True)
    vehicletype = models.CharField(max_length=30, null=True, blank=True)
    model = models.CharField(max_length=30, null=True, blank=True)
    registrationdate = models.DateField(max_length=30, null=True, blank=True)
    chassisnumber = models.CharField(max_length=30, null=True, blank=True)
    enginenumber = models.CharField(max_length=30, null=True, blank=True)

class AuthorityTable(models.Model):
    LOGIN = models.ForeignKey(LoginTable,on_delete=models.CASCADE)
    name = models.CharField(max_length=30, null=True, blank=True)
    Authoritytype = models.CharField(max_length=30, null=True, blank=True)
    Phone = models.BigIntegerField( null=True, blank=True)    
    address =  models.CharField(max_length=30, null=True, blank=True)
    latitude = models.FloatField(null=True,blank=True)
    longitude = models.FloatField(null=True,blank=True)

class AlertTable(models.Model):
    alertmessage =  models.CharField(max_length=30, null=True, blank=True)
    VEHICLEID =     models.ForeignKey(VehicleTable,on_delete=models.CASCADE)
    accidentdate = models.DateTimeField(null=True,blank=True)
    alerttime = models.DateTimeField(null=True,blank=True)
    responsestatus = models.CharField(max_length=30, null=True, blank=True)

class contactTable(models.Model):
    userId = models.ForeignKey(UserTable,on_delete=models.CASCADE)
    contactname = models.CharField(max_length=30, null=True, blank=True)
    phone = models.BigIntegerField( null=True, blank=True)
    email = models.CharField(max_length=30, null=True, blank=True)
    address =  models.CharField(max_length=30, null=True, blank=True)

class MemberTable(models.Model):
    userId = models.ForeignKey(UserTable,on_delete=models.CASCADE)
    membername = models.CharField(max_length=30, null=True, blank=True)
    relationship  =  models.CharField(max_length=30, null=True, blank=True)
    phone = models.BigIntegerField( null=True, blank=True)
    email = models.CharField(max_length=30, null=True, blank=True)
    address = models.CharField(max_length=30, null=True, blank=True)
    createdate = models.DateTimeField(null=True,blank=True)



