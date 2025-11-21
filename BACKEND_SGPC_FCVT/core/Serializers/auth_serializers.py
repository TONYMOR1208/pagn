from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ("email", "nombres", "apellidos", "identificacion", "password")

    def validate(self, data):
        validate_password(data["password"], user=User(**data))
        return data

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


# core/Serializers/auth_serializers.py

class ProfileSerializer(serializers.ModelSerializer):
    facultad = serializers.CharField(source="facultad.nombre", default=None)
    carrera = serializers.CharField(source="carrera.nombre", default=None)
    avatar_url = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id", "email", "nombres", "apellidos", "rol",
            "identificacion", "facultad", "carrera",
            "fecha_registro", "avatar_url"
        ]

    def get_avatar_url(self, obj):
        request = self.context.get("request")
        if obj.avatar:
            return request.build_absolute_uri(obj.avatar.url)
        return None


class AvatarUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["avatar"]
