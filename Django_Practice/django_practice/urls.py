from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home_index.html'), name='home_index'),
    path('admin/', admin.site.urls),
    path('task_app/', include('task_app.urls')),
    path('intern_app/', include('intern_app.urls')),
    path('crud_app/', include('crud_app.urls')),
    path('rest_app/', include('rest_app.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
