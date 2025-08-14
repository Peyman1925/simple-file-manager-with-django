from django.shortcuts import render
from django.http import JsonResponse
from .models import Folder, File
from django.views.decorators.csrf import csrf_exempt
import os

def file_manager(request, folder_id=None):
    current_folder = Folder.objects.get(pk=folder_id) if folder_id else None
    folders = Folder.objects.filter(parent=current_folder)
    files = File.objects.filter(folder=current_folder)
    
    context = {
        'folders': folders,
        'files': files,
        'current_folder': current_folder,
        'breadcrumbs': get_breadcrumbs(current_folder) if current_folder else []
    }
    return render(request, 'home.html', context)

@csrf_exempt
def create_folder(request):
    if request.method == 'POST':
        parent_id = request.POST.get('parent_id')
        name = request.POST.get('name')
        parent = Folder.objects.get(pk=parent_id) if parent_id else None
        Folder.objects.create(name=name, parent=parent)
        return JsonResponse({'success': True})

@csrf_exempt
def delete_folder(request, folder_id):
    Folder.objects.get(pk=folder_id).delete()
    return JsonResponse({'success': True})

@csrf_exempt
def upload_file(request):
    if request.method == 'POST':
        folder_id = request.POST.get('folder_id')
        file = request.FILES.get('file')
        folder = Folder.objects.get(pk=folder_id) if folder_id else None
        File.objects.create(file=file, folder=folder)
        return JsonResponse({'success': True})

@csrf_exempt
def delete_file(request, file_id):
    File.objects.get(pk=file_id).delete()
    return JsonResponse({'success': True})

def get_breadcrumbs(folder):
    breadcrumbs = []
    while folder:
        breadcrumbs.insert(0, {'name': folder.name, 'id': folder.id})
        folder = folder.parent
    return breadcrumbs