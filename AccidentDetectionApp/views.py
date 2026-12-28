from django.db import models
from django.http import HttpResponse, request
from django.shortcuts import redirect, render
from django.views import View

from AccidentDetectionApp.serializer import AlertSerializer, LoginSerializer, MemberSerializer, UserSerializer, VehicleSerializer, contactSerializer
from AccidentDetectionApp.form import AuthorityForm
from AccidentDetectionApp.models import AlertTable, AuthorityTable, LoginTable, MemberTable, UserTable, VehicleTable, contactTable

# Create your views here.

class LoginPage(View):
    def get(self, request):
        return render(request, 'login.html')
    def post(self,request):
        username1=request.POST['username']
        password1=request.POST['password']
        print(username1)
        print(password1)

        login_obj=LoginTable.objects.get(Username=username1,password=password1)
        print("$$$$$$$$$$$$$$$$$$",login_obj)
        request.session['userid']=login_obj.id
        print(request.session['userid'])

        if login_obj.usertype=="admin":
            return HttpResponse('''<script>alert("admin_home");window.location=("AdminDashboard")</script>''')
        else:
             return HttpResponse('''<script>alert("invaliduser");window.location=("login")</script>''')

class AdminDashboard(View):
    def get(self, request):
            return render(request, 'admindashboard.html')
    



class AccidentAlert(View):
    def get(self, request):
        obj = AlertTable.objects.all()
        return render(request, 'accident_alert_management.html', {'alert':obj})

class ManageAuthority(View):
    def get(self, request):
        obj = AuthorityTable.objects.all() 
        return render(request, 'manage_authority.html',{'authority':obj})


class ManageUser(View):
    def get(self, request):
        obj = UserTable.objects.all()
        return render(request, 'manage_user.html',{'user':obj})

class ManageVehicle(View):
    def get(self, request):
        obj = VehicleTable.objects.all()
        return render(request, 'manage_vehicle.html',{'vehicle':obj})

class DeleteUser(View):
    def get(self,request,id):
        c1=LoginTable.objects.get(id=id)
        c1.delete()
        return redirect('/ManageUser')
        
class DeleteAuthority(View):
    def get(self,request,id):
        c1=LoginTable.objects.get(id=id)
        c1.delete()
        return redirect('/ManageAuthority')

class DeleteVehicle(View):
     def get(self,request,id):
            c1=VehicleTable.objects.get(id=id)
            c1.delete()
            return redirect('/ManageVehicle')

     
class DeleteAlert(View):
    def get(self,request,id):
        c1=AlertTable.objects.get(id=id)
        c1.delete()
        return redirect('/AccidentAlert')

class AddAuthority(View):
    def get(self,request):
        return render(request, 'Add_authority.html') 
    def post(self,request):
        f=AuthorityForm(request.POST)
        if f.is_valid():
            form=f.save(commit=False)
            form.LOGIN=LoginTable.objects.create(Username=request.POST['username'],password=request.POST['password'],usertype='authority')
            form.save()
            return HttpResponse('''<script>alert("authority_added_successfully");window.location=("ManageAuthority")</script>''')

class EditAuthority(View):
    def get(self,request,id):
        obj=AuthorityTable.objects.get(id=id)
        return render(request,'Edit_authority.html',{'authority': obj})


    def post(self,request,id):
            obj=AuthorityTable.objects.get(id=id)
            f=AuthorityForm(request.POST, instance=obj)
            if f.is_valid():
                f.save()
                return HttpResponse('''<script>alert("authority_edited_successfully");window.location=("/ManageAuthority")</script>''')


            

# //////////////////////////////////////////////// API ////////////////////////////////////////
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class UserReg_api(APIView):
    def post(self,request):
        print("#######################",request.data)
        user_serial=UserSerializer(data=request.data)
        login_serial=LoginSerializer(data=request.data)
        print("#######################",user_serial.is_valid())
        print("#######################",login_serial.is_valid())
        data_valid=user_serial.is_valid()
        login_valid=login_serial.is_valid()
        if data_valid and login_valid:
            login_profile=login_serial.save(usertype='user')
            user_serial.save (LOGIN=login_profile)

            return Response(user_serial.data,status=status.HTTP_201_CREATED)
        return Response({
                'login error_errors':user_serial.errors if not login_valid else None,

                'user_ errors':user_serial.errors if not data_valid else None
        },status=status.HTTP_400_BAD_REQUEST
        )



class LoginPage_api(APIView):
    def post(self,request):
        response_dict={}
        username=request.data.get('Username')
        password=request.data.get('password')
        if not username or not password:
            response_dict['message']="failed"
            return Response(response_dict,status=status.HTTP_400_BAD_REQUEST)
        t_user=LoginTable.objects.filter(Username=username,password=password).first()
        if not t_user:
            response_dict['message']="invalid user"
            return Response(response_dict,status=status.HTTP_404_NOT_FOUND)
        else:

            response_dict['message']="success"
            response_dict['login_id']=t_user.id
            response_dict['usertype']=t_user.usertype
            return Response(response_dict,status=status.HTTP_200_OK)



class ViewVehicle_api(APIView):
    

    def get(self, request, loginid):
        try:
            # Get login record
            t_user = LoginTable.objects.get(id=loginid)

            # Get user profile using LOGIN foreign key
            t_userid = UserTable.objects.get(LOGIN=t_user)

            # Get vehicles belonging to this user
            vehicles = VehicleTable.objects.filter(userId=t_userid)

            serializer = VehicleSerializer(vehicles, many=True)

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        except LoginTable.DoesNotExist:
            return Response(
                {'message': 'Login user not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        except UserTable.DoesNotExist:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )


    

    def post(self, request, loginid):
        try:
            t_user = LoginTable.objects.get(id=loginid)
            t_userid = UserTable.objects.get(LOGIN=t_user)

            VehicleTable.objects.create(
                userId=t_userid,
                vehicleNumber=request.data.get('vehicleNumber'),
                vehicletype=request.data.get('vehicletype'),
                model=request.data.get('model'),
                registrationdate=request.data.get('registrationdate'),
                chassisnumber=request.data.get('chassisnumber'),
                enginenumber=request.data.get('enginenumber')
            )

            return Response(
                {'message': 'success'},
                status=status.HTTP_201_CREATED
            )

        except LoginTable.DoesNotExist:
            return Response(
                {'message': 'Login user not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        except UserTable.DoesNotExist:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

class Viewcontact_api(APIView):
    def get(self,request):
        d=contactTable.objects.all()
        serializer=contactSerializer(d,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)    



class ViewAlert_api(APIView):
    def get(self,request):
        d=AlertTable.objects.all()
        serializer=AlertSerializer(d,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)



class ViewMember_api(APIView):
    def get(self,request):
        d=MemberTable.objects.all()
        serializer=MemberSerializer(d,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)        
        



    
