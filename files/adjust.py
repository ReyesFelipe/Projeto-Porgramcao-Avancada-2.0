import os
from pathlib import Path
import hashlib
import mimetypes
import shutil
import pandas as pd
from datetime import datetime as DT
from PIL import Image
import subprocess
import cv2
from .models import Arquivo

from django.contrib import messages
from django.utils.html import format_html

def fileOrganize(request, address):
    """Roda depois que o arquivo foi salvo. Coloque aqui a sua lógica."""
    for add in address:
        datas = (fileData(add))
        if (os.path.exists(datas["urlNew"])):
            os.remove(datas["url"])
        else:
            Path(datas["folder"]).mkdir(parents=True, exist_ok=True) #Cria a pasta, caso não exista
            shutil.move(datas["url"], datas["urlNew"])
        Arquivo.objects.create(
            name      = datas["name"],
            extension = datas["extension"],
            type      = datas["type"],
            folder    = datas["folder"],
            url       = datas["urlNew"],
            hash      = datas["hash"],
            size      = datas["size"],
            width     = datas.get("width"),
            height    = datas.get("height"),
            modified  = datas.get("modified"),
            )

def album():
    filesBD = Arquivo.objects.all().order_by("name")
    exit = []
    res = 180
    for v1 in filesBD:
        padding1 = 0
        padding2 = 0
        if (v1.width is None or v1.height is None or v1.width == 0 or v1.height == 0):
            width = res
            height = res
        elif (v1.width>v1.height):
            width = res
            height = int(res/v1.width*v1.height)
            padding1 = int((res-height)/2)
        else:
            height = res
            width = int(res/v1.height*v1.width)
            padding2 = int((res-width)/2)
        file = v1.url
        if (v1.extension in ["jpg", "gif", "png", "jpeg"]):
            type = "image"
        elif (v1.extension in ["mp4", "webm", "ogg"]):
            type = "video"
        else:
            type = "image"
            if (v1.type=="Imagem"):
                file = "media/icons/image.png"
            elif (v1.type=="Vídeo"):
                file = "media/icons/video.png"
            elif (v1.type=="Áudio"):
                file = "media/icons/audio.png"
            elif (v1.type=="Gráfico"):
                file = "media/icons/grafico.png"
            elif (v1.type=="Web"):
                file = "media/icons/web.png"
            elif (v1.type=="Programação"):
                file = "media/icons/programacao.png"
            elif (v1.type=="Texto"):
                if (v1.extension=="pdf"):
                    file = "media/icons/pdf.png"
                else:
                    file = "media/icons/texto.png"
            elif (v1.type=="Planilha"):
                file = "media/icons/planilha.png"
            elif (v1.type=="Slider"):
                file = "media/icons/slider.png"
            elif (v1.type=="Banco de Dados"):
                file = "media/icons/BD.png"
            elif (v1.type=="Compactado"):
                file = "media/icons/compactado.png"
            elif (v1.type=="Jogos"):
                file = "media/icons/jogos.png"
            elif (v1.type=="3D"):
                file = "media/icons/3d.png"
            elif (v1.type=="Imagem de Disco"):
                file = "media/icons/imagem de disco.png"
        exit.append({
            "name": v1.name,
            "file": file,
            "type": type,
            "width": width,
            "height": height,
            "style1": f"background:#eeeeee; width:{res}px; height:{res}px; margin:4px; padding:{padding1}px {padding2}px; float:left;",
            "style2": f"width:{res}px;font-weight:bold; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;"})
    return exit

def fileData(files):
    url = files
    files = Path(files)
    info = files.stat()
    hash = fileHash(files)
    ext = files.suffix.lstrip(".").lower()
    extAux = searchExt([ext])
    type = extAux.loc[ext, "type"]
    folder = f"media/record_files/{extAux.loc[ext, 'folder']}/"
    TM, _ = mimetypes.guess_type(files.name)
    url = str(files.resolve())
    if type == "Imagem":
        with Image.open(url) as img:
            width, height = img.size
        duration = "0:00:00"
    elif type == "Vídeo":
        video = cv2.VideoCapture(url)
        if not video.isOpened():
            width = 0
            height = 0
        else:
            video.set(cv2.CAP_PROP_ORIENTATION_AUTO, 0)#ignora a rotação
            width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
            video.release()
        duration = "0:00:00"
    else:
        width = 0
        height = 0
        duration = "0:00:00"
    return {
        "name": files.stem,
        "extension": ext,
        "url": str(files.resolve()),
        "urlNew": f"{folder}/{hash}.{ext}",
        "folder": f"{folder}",
        "hash": hash,
        "type": extAux.loc[ext, "type"],
        "type_mime": TM or "desconhecido",
        "size": info.st_size,
        "created": DT.fromtimestamp(info.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "modified": DT.fromtimestamp(info.st_mtime).isoformat(sep=" ", timespec="seconds"),
        "width": width,
        "height": height,
        "duration": duration
        }

def searchExt(extensions):
    global base
    base = Path(__file__).resolve().parent.parent / "files"
    global fileExt
    fileExt = base / "ext/extensions.csv"
    global fileExtAll
    fileExtAll = base / "ext/extensionsAll.csv"
    if not os.path.exists(fileExt):
        ext = searchExtAll(extensions)
        #saveExt(ext)
        return pd.DataFrame(ext).set_index("extension")
    else:
        ext = pd.read_csv(fileExt, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        extAux = ext.set_index("extension")
        newExtensions, exitExtensions = [], []
        for key in extensions:
            key = key.strip().lstrip(".").lower()
            if not key in extAux.index:
                newExtensions.append(key)
            else:
                exitExtensions.append({
                    "extension": key,
                    "type": extAux.loc[key]["type"],
                    "folder": extAux.loc[key]["folder"],
                    "software": extAux.loc[key]["software"],
                    "description": extAux.loc[key]["description"],
                    "frequency": extAux.loc[key]["frequency"]})
        if (newExtensions):
            newExt = searchExtAll(newExtensions)
            ext = ext.to_dict("records") + newExt
            saveExt(ext)
            return pd.DataFrame(exitExtensions + newExt).set_index("extension")
        else:
            return pd.DataFrame(exitExtensions).set_index("extension")

def searchExtAll(extensions):
    df = pd.read_csv(fileExtAll, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    #return [df, 1, 2]
    df = df.set_index("extension")
    result = []
    for key in extensions:
        key = key.strip().lstrip(".").lower()
        if key in df.index:
            result.append({
                "extension": key,
                "type": df.loc[key]["type"],
                "folder": df.loc[key]["folder"],
                "software": df.loc[key]["software"],
                "description": df.loc[key]["description"]})
        else:
            result.append({
                "extension": key,
                "type": "Anonym",
                "folder": "anonym",
                "software": "Desconhecido",
                "description": "Sem Descrição"})
    return result

def saveExt(save):
    pd.DataFrame(save).to_csv(fileExt, index=False, encoding="utf-8-sig")

def fileHash(urlHash, codeHash="sha256"):
    with open(urlHash, "rb") as AF:
        return hashlib.file_digest(AF, codeHash).hexdigest()
