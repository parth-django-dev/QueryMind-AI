from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .serializers import WorkspaceSerializer


class WorkspaceCreateView(generics.CreateAPIView):
    serializer_class = WorkspaceSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

