from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse 
from .models import StudentDetail
from .forms import StudentForm

# Create your views here.
def homepage(request):
    student_list = StudentDetail.objects.all()
    context = {
        "students" : student_list
    }
    return render(request,"homepage.html",context)
def add_student(request):
    if request.method == "POST" :
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("homepage")
    form = StudentForm()
    context = {
        "form" : form
    }
    return render(request,"add_student.html",context)
'''get or view method'''
'''
def details(request,id):
    #given_id = f"selected id :{id}"
    #return HttpResponse(given_id)
    #ANOTHER METHOD
    student = get_object_or_404(StudentDetail,pk=id)
    form = StudentForm(instance=student)
    context = {
        "form" : form
    }
    return render(request, "view_details.html", context)
    '''
def details(request, id):
    student = get_object_or_404(StudentDetail, pk=id)
    
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("homepage") # Redirect after success
    else:
        # This 'else' ensures we only create a fresh form on GET requests
        form = StudentForm(instance=student)
    
    # This context will now correctly hold either the fresh form (GET) 
    # or the form with validation errors (POST fail)
    context = {"form": form, "student": student}
    return render(request, "view_details.html", context)

def delete_student(request,id):
     student = get_object_or_404(StudentDetail,pk=id)
     student.delete()
     return redirect("homepage")