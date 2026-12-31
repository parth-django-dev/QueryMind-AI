from django.urls import path
from .views import WorkspaceListCreateView, WorkspaceDetailView, MembershipListCreateView

urlpatterns = [
    path('', WorkspaceListCreateView.as_view(), name="workspace-list-create"),
    path('<uuid:pk>/', WorkspaceDetailView.as_view(), name="workspace-detail"),
    path('<uuid:workspace_id>/members/', MembershipListCreateView.as_view(), name='workspace-members'),
]
