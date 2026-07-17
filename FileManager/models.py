from django.contrib.auth.models import User
import hashlib
from django.db import models
from django.utils import timezone



class Commit(models.Model):
    hash = models.CharField(max_length=40)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    dateEdited = models.DateField("Date Last Edited", default=timezone.now())
    message = models.CharField(max_length=200)
    parent = models.CharField(max_length=40)
    # file = models.ForeignKey("file", on_delete=models.CASCADE)

    def create_hash(self, input):
        sha1_hash = hashlib.sha1()
        sha1_hash.update(input.encode('utf-8'))
        return sha1_hash.hexdigest()

    def __str__(self):
        return self.editor



class File(models.Model):
    fileName = models.CharField("File Name", max_length=200)
    head = models.ForeignKey(Commit,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.fileName