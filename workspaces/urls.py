from django.urls import path

from .views import WorkspaceCreateView

urlpatterns = [
    path('', WorkspaceCreateView.as_view(), name="workspace-create"),
]
