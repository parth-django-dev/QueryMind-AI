from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import Membership, Workspace

User = get_user_model()


class WorkspaceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workspace
        fields = ['id', 'name', 'description', 'owner', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']


class MembershipSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(write_only=True)

    class Meta:
        model = Membership
        fields = ['id', 'user', 'username', 'email', 'role', 'joined_at']
        read_only_fields = ['id', 'user', 'joined_at']

    def validate(self, attrs):
        email = attrs.pop('email')
        workspace = self.context['workspace']
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist as exc:
            raise serializers.ValidationError({'email': 'No user found with this email.'}) from exc

        if workspace.owner_id == user.pk:
            raise serializers.ValidationError({'email': 'This user already owns the workspace.'})

        if Membership.objects.filter(workspace=workspace, user=user).exists():
            raise serializers.ValidationError({'email': 'This user is already a member.'})

        attrs['user'] = user
        return attrs

class MembershipRoleUpdateSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Membership
        fields = ['role']
        