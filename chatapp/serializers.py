from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'password')

        def create(self, validation_data):
            user = User.objects.create_user(**validation_data)
            return user
        
class UserListSerailizers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username')

class ConversationSErializers(serializers.ModelSerializer):
    participants = UserListSerailizers(many=True, read_only = True)
    class Meta:
        model = Conversation
        fields = ('id', 'participants','created_at')

        def to_represenataion(self, instance):
            representation = super().to_represenataion(instance)
            return representation
        
class MessageSerializers(serializers.ModelSerializer):
    sender = UserListSerailizers()
    participants = serializers.SerializerMethodField()
    class Meta:
        model = Message
        fields = ('id', 'conversation', 'sender', 'content', 'timestamp', 'participants')

        def get_participants(self,obj):
            return UserListSerailizers(obj.conversation.participants.all(), many = True)

class CreateMessageSerializers(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ('conversation', 'content')