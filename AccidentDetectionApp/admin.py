from django.contrib import admin

from AccidentDetectionApp.models import *

# Register your models here.
admin.site.register(LoginTable)
admin.site.register(UserTable)
admin.site.register(VehicleTable)
admin.site.register(LocationTable)
admin.site.register(AuthorityTable)
admin.site.register(AlertTable)
admin.site.register(contactTable)
admin.site.register(MemberTable)