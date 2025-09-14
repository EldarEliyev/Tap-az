from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import viewsets

from .models import SubCategory, Comment, Location, Elan
from .serializers import SubCategorySerializer, CommentSerializer, LocationSerializer, ElanSerializer
from .forms import CommentForm, ElanForm
from .tasks import send_created_elan_email

class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer

class ElanViewSet(viewsets.ModelViewSet):
    queryset = Elan.objects.all()
    serializer_class = ElanSerializer


# Comment CRUD
def comment_list(request):
    comments = Comment.objects.all()
    return render(request, "comment_list.html", {"comments": comments})

def create_comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm()
    return render(request, "create_comment.html", {"form": form})

def update_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm(instance=comment)
    return render(request, "update_comment.html", {"form": form})

def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        comment.delete()
        return redirect("comment_list")
    return render(request, "delete_comment.html", {"comment": comment})

# Elan CRUD
def elan_list(request):
    elanlar = Elan.objects.all()
    return render(request, "elan_list.html", {"elanlar": elanlar})

def create_elan(request):
    if request.method == "POST":
        form = ElanForm(request.POST, request.FILES)
        if form.is_valid():
            elan = form.save()
            send_created_elan_email.delay(elan.title)
            return redirect("elan_list")
    else:
        form = ElanForm()
    return render(request, "create_elan.html", {"form": form})

def update_elan(request, pk):
    elan = get_object_or_404(Elan, pk=pk)
    if request.method == "POST":
        form = ElanForm(request.POST, request.FILES, instance=elan)
        if form.is_valid():
            form.save()
            return redirect("elan_list")
    else:
        form = ElanForm(instance=elan)
    return render(request, "update_elan.html", {"form": form})

def delete_elan(request, pk):
    elan = get_object_or_404(Elan, pk=pk)
    if request.method == "POST":
        elan.delete()
        return redirect("elan_list")
    return render(request, "delete_elan.html", {"elan": elan})
