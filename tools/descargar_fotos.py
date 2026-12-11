#!/usr/bin/env python3
"""Descarga originales JPEG verificados del sitio oficial. Sin dependencias."""
import concurrent.futures
import json
from pathlib import Path
import struct
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
CONFIG=ROOT/'photo-sources.js'
PREFIX='globalThis.SUSHI_PHOTOS = '
photos=json.loads(CONFIG.read_text(encoding='utf-8').strip().removeprefix(PREFIX).removesuffix(';'))

# Verifica SOF (dimensiones reales JPEG); rechaza HTML, archivos truncados y fotos pequeñas.
def jpeg_size(data):
    if not data.startswith(b'\xff\xd8') or not data.endswith(b'\xff\xd9'):
        raise ValueError('JPEG inválido')
    i=2
    while i<len(data)-4:
        if data[i]!=255: raise ValueError('Marcador JPEG inválido')
        while i<len(data) and data[i]==255: i+=1
        marker=data[i]; i+=1
        if marker in (0xD8,0xD9,0x01) or 0xD0<=marker<=0xD7: continue
        size=int.from_bytes(data[i:i+2],'big')
        if size<2 or i+size>len(data): raise ValueError('Segmento JPEG inválido')
        if marker in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
            h,w=struct.unpack('>HH',data[i+3:i+7]);return w,h
        if marker==0xDA:break
        i+=size
    raise ValueError('No se encontraron dimensiones JPEG')

folder=ROOT/'img'/'hd';folder.mkdir(parents=True,exist_ok=True)
def download(entry):
    key,p=entry
    if not p.get('url'):
        return key,p.get('local'),'Foto aportada; se conserva.'
    path=folder/(key+'.jpg')
    try:
        if path.exists():
            data=path.read_bytes()
            try:
                w,h=jpeg_size(data)
                if min(w,h)<600: raise ValueError('Foto demasiado pequeña')
                return key,path.relative_to(ROOT).as_posix(),f'{w}x{h} (local)'
            except ValueError: pass
        if not p['url'].startswith('https://sushilike.cl/wp-content/uploads/'):
            raise ValueError('URL fuera del sitio oficial')
        request=urllib.request.Request(p['url'],headers={'User-Agent':'SushiLikePhotoSync/1.0'})
        with urllib.request.urlopen(request,timeout=12) as res:
            data=res.read(5_000_001)
        if len(data)>5_000_000: raise ValueError('Archivo demasiado grande')
        w,h=jpeg_size(data)
        if min(w,h)<600: raise ValueError(f'Resolución insuficiente: {w}x{h}')
        tmp=path.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(path)
        return key,path.relative_to(ROOT).as_posix(),f'{w}x{h}, {len(data)//1024} KB'
    except Exception as e:
        return key,None,f'No descargado ({e}); se conserva enlace oficial y respaldo.'

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
    for key,local,msg in executor.map(download,photos.items()):
        photos[key]['local']=local
        print(f'{key}: {msg}')
CONFIG.write_text(PREFIX+json.dumps(photos,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print(f'Copias locales disponibles: {sum(bool(p["local"]) for p in photos.values())}/{len(photos)}')
