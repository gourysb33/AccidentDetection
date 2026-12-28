from rest_framework  import serializers

from AccidentDetectionApp.models import *

class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model=LoginTable
        fields=['Username','password']



class UserSerializer(serializers.ModelSerializer):
    class Meta():
        model=UserTable
        fields=['name','age','gender','address','email','phone']

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model=LocationTable
        fields=['vehicleid','latitude','longitude','status','datetime']



class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model=VehicleTable
        fields=['userId','vehicleNumber','vehicletype','model','registrationdate','chassisnumber','enginenumber']



class AuthoritySerializer(serializers.ModelSerializer):
    class Meta:
        model=AuthorityTable
        fields=['LOGIN','name','Authoritytype','Phone','address','latitude','longitude']


class AlertSerializer(serializers.ModelSerializer):
    class Meta:
       model=AlertTable
       fields=['alertmessage','VEHICLEID','accidentdate','alerttime','responsestatus']


class contactSerializer(serializers.ModelSerializer):
    class Meta:
        model=contactTable
        fields=['userId','contactname','phone','email','address']


class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model=MemberTable
        fields=['userId','membername','relationship','phone','email','address','createdate']               




    