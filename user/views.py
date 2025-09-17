from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from user.serializers import UserDetailSerializer


class CreateUserView(generics.CreateAPIView):
    serializer_class = UserDetailSerializer


class ManageUserView(generics.RetrieveUpdateAPIView):
    serializer_class = UserDetailSerializer
    permission_classes = (IsAuthenticated,)

    def get_object(self):
        return self.request.user
