from django.forms import ModelForm

from AccidentDetectionApp.models import AlertTable, AuthorityTable, LocationTable, LoginTable, MemberTable, UserTable, VehicleTable, contactTable

class LoginForm(ModelForm):
    class Meta():
        model = LoginTable
        fields = ["Username","password","usertype"]

class UserForm(ModelForm):
    class Meta(): 
        model = UserTable 
        fields = ["name","age","gender","address","email","phone","LOGIN"]   

class LocationForm(ModelForm):
    class Meta():
        model = LocationTable    
        fields = ["vehicleid","latitude","longitude","status","datetime"]  

class VehicleForm(ModelForm):
    class Meta(): 
        model = VehicleTable    
        fields = ["userId","vehicleNumber","vehicletype","model","registrationdate","chassisnumber","enginenumber"]

class AuthorityForm(ModelForm):
    class Meta():  
        model = AuthorityTable
        fields = ["name","Authoritytype","Phone","address","latitude","longitude"]    

class AlertForm(ModelForm):
    class Meta():    
        model = AlertTable
        fields = ["alertmessage","VEHICLEID","accidentdate","alerttime","responsestatus"]

class ContactForm(ModelForm):
    class Meta():        
       model = contactTable
       fields = ["userId","contactname","phone","email","address"]

class MemberForm(ModelForm):
    class Meta():     
        model = MemberTable
        fields = ["userId","relationship","phone","email","address"]
        
