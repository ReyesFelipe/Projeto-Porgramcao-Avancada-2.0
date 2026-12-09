from django.conf import settings
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.shortcuts import redirect, render

from .adjust import fileOrganize, album
from .models import Arquivo

def index(request):
    if request.method == 'POST':
        fileList = request.FILES.getlist('uploads')

        if not fileList:
            messages.error(request, 'Selecione pelo menos um arquivo.')
            return redirect('index')

        storage = FileSystemStorage(location=settings.UPLOAD_TMP_DIR)

        names = []
        for file in fileList:
            names.append(storage.path(storage.save(file.name, file)))
        fileOrganize(request, names)
        return redirect('index')
    arquivos = album()
    
    return render(
        request,
        'files/index.html', 
        {'arquivos': arquivos,}
    )
