from django.urls import path
from.views import comment_list, create_comment, update_comment, delete_comment, elan_list, create_elan, update_elan, delete_elan

urlpatterns = [
    path("comments/",  comment_list,  name="comment_list"),
    path("create_comment/",  create_comment, name="create_comment"),
    path("update_comment/<int:pk>/",  update_comment, name="update_comment"),
    path("delete_comment/<int:pk>/",  delete_comment,  name="delete_comment"),

    path("elanlar/",  elan_list,  name="elan_list"),
    path("create_elan/",  create_elan,  name="create_elan"),
    path("update_elan/<int:pk>/",  update_elan,  name="update_elan"),
    path("delete_elan/<int:pk>/",  delete_elan,  name="delete_elan"),
    
]