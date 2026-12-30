from django.shortcuts import redirect, render

from intern_app.forms import InternForm
from intern_app.models import Intern


# Day 10: Create (form.save) and Read (Intern.objects.all) on one page
def intern_list(request):
    if request.method == 'POST':
        form = InternForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('intern_list')   # Post-Redirect-Get: a refresh cannot add the record twice
    else:
        form = InternForm()
    interns = Intern.objects.all()

    return render(request, 'intern_list.html', {'form': form, 'interns': interns})
