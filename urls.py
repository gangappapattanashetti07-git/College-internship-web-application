from django.urls import path
from .views import *

urlpatterns=[
    path("student/",Studentform),
    path("studview/",studentview),
    path('studentdell/<int:std_id>/',studentdell),
]
