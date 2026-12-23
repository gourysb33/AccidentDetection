from rest_framework.serializers import ModelSerializer

from AccidentDetectionApp.models import *

class LoginSerializer(ModelSerializer):
    class Meta():
        model=LoginTable
        fields=['Username','password']



class UserSerializer(ModelSerializer):
    class Meta():
        models=UserTable
        fields=['name','age','gender','address','email','phone']

class LocationSerializer(ModelSerializer):
    class Meta():
        models=LocationTable
        fields=['vehicleid','latitude','longitude','status','datetime']



class VehicleSerializer(ModelSerializer):
    class Meta() :
        models=VehicleTable
        fields=['userId','vehicleNumber','vehicletype','model','registrationdate','chassisnumber','enginenumber']



class AuthoritySerializer(ModelSerializer):
    class Meta():
        models=AuthorityTable
        fields=['LOGIN','name','Authoritytype','Phone','address','latitude','longitude']


class AlertSerializer(ModelSerializer):
    class Meta() :
       models=AlertTable
       fields=['alertmessage','VEHICLEID','accidentdate','alerttime','responsestatus']


class contactSerializer(ModelSerializer):
    class Meta():
        models=contactTable
        fields=['userId','contactname','phone','email','address']


class MemberSerializer(ModelSerializer):
    class Meta():
        models=MemberTable
        fields=['userId','membername','relationship','phone','email','address','createdate']               






