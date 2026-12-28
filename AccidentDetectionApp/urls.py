from django.urls import path

from AccidentDetectionApp.views import *



urlpatterns = [
    path('', LoginPage.as_view(), name='LoginPage'),
    path('AccidentAlert', AccidentAlert.as_view(), name='AccidentAlert'),
    path('ManageAuthority', ManageAuthority.as_view(), name='ManageAuthority'),
    path('ManageUser', ManageUser.as_view(), name='ManageUser'),
    path('ManageVehicle', ManageVehicle.as_view(), name='ManageVehicle'),
    path('AdminDashboard',AdminDashboard.as_view(), name='AdminDashboard'),
    path('DeleteUser/<int:id>',DeleteUser.as_view(), name='DeleteUser'),
    path('DeleteAuthority/<int:id>',DeleteAuthority.as_view(), name='DeleteAuthority'),
    path('DeleteVehicle/<int:id>',DeleteVehicle.as_view(), name='DeleteVehicle'),
    path('DeleteAlert/<int:id>',DeleteAlert.as_view(),name='DeleteAlert'),
    path('AddAuthority',AddAuthority.as_view(),name='AddAuthority'),
    path('EditAuthority/<int:id>',EditAuthority.as_view(),name='EditAuthority'),






    path('UserRegistration',UserReg_api.as_view(),name='UserRegistration'),
    path('LoginPage',LoginPage_api.as_view(),name='LoginPage'),
    path('Vehicle/<int:loginid>',ViewVehicle_api.as_view(),name='Vehicle'),
    path('contact',Viewcontact_api.as_view(),name='contact'),
    path('Alert',ViewAlert_api.as_view(),name='Alert'),
    path('Member',ViewMember_api.as_view(),name='Member'),

]
