Iniciar o projeto Django

```
Executar Servidor
python manage.py runserver

Modificando o arquivo CSS, utilize Ctrl+F5 para atualizar. Utilizando F5, atualizará a página, mas utlizará a cópia do arquivo armazenada no CACHE do navegador e não terá as atualizações da modificação
```

```
Instalar a biblioteca Pandas
pip install pandas
```

```
Instalar a biblioteca Pillow
pip install pillow opencv-python
```

```
Instalar a biblioteca FFmpeg
winget install Gyan.FFmpeg
```

```
python -m venv venv
. venv/bin/activate
pip install django
django-admin startproject project .
```

```
Banco de Dados sqlite3
Rode com o servidor parado - Ctrl+C
E depois de criar ou moodificar o Banco de Dados em models.py
python manage.py makemigrations
python manage.py migrate
```

Configurar o git

```
git config --global user.name 'Seu nome'
git config --global user.email 'seu_email@gmail.com'
git config --global init.defaultBranch main
# Configure o .gitignore
git init
git add .
git commit -m 'Mensagem'
git remote add origin URL_DO_GIT
```

```
PowerShall
Get-ExecutionPolicy: Restricted
Set-ExecutionPolicy AllSigned -Force
Get-ExecutionPolicy: AllSigned
```

```
Criar um usuário administrador:
python manage.py createsuperuser
Depois acesse http://127.0.0.1:8000/admin/
```

```
Utilizando arquivos de uploads
Colocar no arquivo settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
A pasta precisa estar na raiz ou não será reconhecido para ser vizualizado
Colocar no arquivo urls.py
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```
