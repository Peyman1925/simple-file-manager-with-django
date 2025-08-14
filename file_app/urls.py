from django.urls import path
from .views import *

urlpatterns = [
    path('', file_manager, name='file_manager'),
    path('folder/<int:folder_id>/', file_manager, name='folder_view'),
    path('create-folder/', create_folder, name='create_folder'),
    path('delete-folder/<int:folder_id>/', delete_folder, name='delete_folder'),
    path('upload-file/', upload_file, name='upload_file'),
    path('delete-file/<int:file_id>/', delete_file, name='delete_file'),
]