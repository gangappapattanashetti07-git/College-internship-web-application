from django.shortcuts import render,redirect
from .models import Student
# Create your views here.
def Studentform(request):
    if request.method == 'POST':

        fname=request.POST.get("first_name")
        lname=request.POST.get('last_name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        gender=request.POST.get('gender')
        date_of_birth=request.POST.get('date_of_birth')
        course=request.POST.get('course')
        year=request.POST.get('year')
        address=request.POST.get('address')

        st=Student()
        st.first_name=fname
        st.last_name=lname
        st.email=email
        st.phone=phone
        st.gender=gender
        st.date_of_birth=date_of_birth
        st.course=course
        st.year=year
        st.address=address
        st.save()
    return render(request,"internship/student_form.html")

def studentview(request):
    sview=Student.objects.all()
    return render(request,"internship/studentview.html",{"sv":sview})

def studentdell(request,std_id):
     stdview=Student.objects.get(id=std_id)
     stdview.delete()
     return redirect("/internship/studview")