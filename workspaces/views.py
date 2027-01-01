from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import PermissionDenied
from .models import Workspace
from .permissions import IsWorkspaceOwnerOrReadOnly
from .serializers import WorkspaceSerializer, MembershipSerializer, MembershipRoleUpdateSerializer


def accessible_workspaces(user):
    return Workspace.objects.filter(
        Q(owner=user) | Q(memberships__user=user)
    ).distinct()

class WorkspaceListCreateView(generics.ListCreateAPIView):
    serializer_class = WorkspaceSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        return accessible_workspaces(self.request.user).order_by('-created_at')

class WorkspaceDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkspaceSerializer
    permission_classes = [IsAuthenticated, IsWorkspaceOwnerOrReadOnly]

    def get_queryset(self):
        return accessible_workspaces(self.request.user)


class MembershipListCreateView(generics.ListCreateAPIView):
    serializer_class = MembershipSerializer
    permission_classes = [IsAuthenticated]

    def get_workspace(self):
        workspace = get_object_or_404(accessible_workspaces(self.request.user), pk=self.kwargs['workspace_id'])

        if self.request.method == 'POST' and workspace.owner_id != self.request.user.pk:
            raise PermissionDenied("Only the owner can add members")
        
        return workspace

    def get_queryset(self):
        workspace = self.get_workspace()
        return workspace.memberships.select_related('user')
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['workspace'] = self.get_workspace()
        return context
    
    def perform_create(self, serializer):
        workspace = self.get_workspace()
        serializer.save(workspace=workspace)
    
class MembershipDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MembershipRoleUpdateSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['patch','delete','options']

    def get_queryset(self):
        workspace = get_object_or_404(accessible_workspaces(self.request.user), pk=self.kwargs['workspace_id'])
        if workspace.owner_id != self.request.user.pk:
            raise PermissionDenied("Only workspace owners can manage members.")
        
        return workspace.memberships.all()