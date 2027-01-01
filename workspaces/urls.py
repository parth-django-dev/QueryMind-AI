from django.urls import path
from .views import WorkspaceListCreateView, WorkspaceDetailView, MembershipListCreateView, MembershipDetailView

urlpatterns = [
    path('', WorkspaceListCreateView.as_view(), name="workspace-list-create"),
    path('<uuid:pk>/', WorkspaceDetailView.as_view(), name="workspace-detail"),
    path('<uuid:workspace_id>/members/', MembershipListCreateView.as_view(), name='workspace-members'),
    path('<uuid:workspace_id>/members/<uuid:pk>/', MembershipDetailView.as_view(), name="membership-detail"),
]
