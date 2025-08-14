from django.db import models
from django.utils import timezone
import os

class Folder(models.Model):
    name = models.CharField(max_length=255)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

def file_upload_path(instance, filename):
    return os.path.join('uploads', instance.folder.name if instance.folder else '', filename)

class File(models.Model):
    file = models.FileField(upload_to=file_upload_path)
    folder = models.ForeignKey(Folder, on_delete=models.CASCADE, null=True, blank=True)
    uploaded_at = models.DateTimeField(default=timezone.now)

    @property
    def file_type(self):
        name = self.file.name.lower()
        if name.endswith(('.pdf')):
            return 'pdf'
        elif name.endswith(('.doc', '.docx')):
            return 'word'
        elif name.endswith(('.xls', '.xlsx')):
            return 'excel'
        elif name.endswith(('.jpg', '.jpeg', '.png', '.gif')):
            return 'image'
        elif name.endswith(('.mp3', '.wav')):
            return 'audio'
        elif name.endswith(('.mp4', '.avi', '.mov')):
            return 'video'
        elif name.endswith(('.zip', '.rar')):
            return 'archive'
        else:
            return 'unknown'