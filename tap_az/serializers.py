from rest_framework import serializers
from .models import Elan, Comment, SubCategory, Location


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = "__all__"

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = "__all__"


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["comment"]

class ElanSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Elan
        fields = ["id", "title", "description", "location", "subcategory", "price", "is_active", "is_vip", "is_premium", "image", "comments"]
