from django.contrib import messages
from django.db.models import Q
from django.shortcuts import redirect, render

from crud_app.models import Intern


# Day 11: Create, Read, Update, Delete and Search on one page.
# The name of the clicked submit button tells the view which action to run.
def index(request):
    interns = Intern.objects.all()

    if request.method == "POST":
        if 'add' in request.POST:
            name = request.POST.get("name")
            email = request.POST.get("email")
            phone = request.POST.get("phone")
            department = request.POST.get("department")
            Intern.objects.create(name=name, email=email, phone=phone, department=department)
            messages.success(request, "Intern added successfully!")
            return redirect('index')

        elif 'update' in request.POST:
            intern_id = request.POST.get("intern_id")
            name = request.POST.get("name")
            email = request.POST.get("email")
            phone = request.POST.get("phone")
            department = request.POST.get("department")
            Intern.objects.filter(id=intern_id).update(
                name=name, email=email, phone=phone, department=department)
            messages.success(request, "Intern updated successfully!")
            return redirect('index')

        elif 'delete' in request.POST:
            intern_id = request.POST.get("intern_id")
            Intern.objects.filter(id=intern_id).delete()
            messages.success(request, "Intern deleted successfully!")
            return redirect('index')

        elif 'search' in request.POST:
            query = request.POST.get("search_query", "")
            interns = Intern.objects.filter(
                Q(name__icontains=query) | Q(email__icontains=query) |
                Q(phone__icontains=query) | Q(department__icontains=query)
            )

    context = {'interns': interns}
    return render(request, "index.html", context=context)
