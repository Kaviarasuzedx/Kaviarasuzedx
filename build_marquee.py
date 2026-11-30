import json, pathlib, base64, html, urllib.request, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parent
manifest=json.loads((ROOT/'logo-manifest.json').read_text())
rows=[['Kling AI', 'Runway', 'Seedance', 'Google Flow', 'Higgsfield', 'Adobe Firefly'], ['ChatGPT Images', 'Nano Banana', 'ElevenLabs', 'Adobe Podcast', 'Autodesk Flow Studio'], ['CVAT', 'Label Studio', 'Labelbox', 'Roboflow', 'Encord'], ['OpenCV', 'FFmpeg', 'Hugging Face', 'ComfyUI', 'Python']]
# These are candidate paths in third-party brand-icon libraries, not verified official files.
lobe={'kling','runway','firefly','elevenlabs','huggingface','comfyui','nanobanana','higgsfield','seedance'}
simple={'python','opencv','ffmpeg','huggingface','labelstudio','labelbox','roboflow','elevenlabs','cvat','encord','comfyui'}
logos=ROOT/'assets/logos'
logos.mkdir(exist_ok=True)
for name,slug in manifest.items():
    if any((logos/(slug+ext)).exists() for ext in ('.svg','.png')): continue
    urls=[]
    if slug in lobe: urls.append('https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@latest/icons/'+slug+'.svg')
    if slug in simple: urls.append('https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/'+slug+'.svg')
    for url in urls:
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
            with urllib.request.urlopen(req,timeout=8) as r: data=r.read(500000)
            if ET.fromstring(data).tag.split('}')[-1]!='svg': continue
            (logos/(slug+'.svg')).write_bytes(data)
            print(name,'candidate downloaded; verify against brand:',url)
            break
        except Exception: pass
missing=[]
parts=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="900" height="360" viewBox="0 0 900 360"><title>Application logo marquee</title><defs><linearGradient id="fade"><stop stop-color="#080808"/><stop offset=".08" stop-color="#080808" stop-opacity="0"/><stop offset=".92" stop-color="#080808" stop-opacity="0"/><stop offset="1" stop-color="#080808"/></linearGradient></defs><rect width="900" height="360" rx="12" fill="#080808"/><rect x="1" y="1" width="898" height="358" rx="11" fill="none" stroke="#74582e"/>']
for i,row in enumerate(rows):
    available=[]
    for name in row:
        slug=manifest[name]
        f=next((logos/(slug+e) for e in ('.svg','.png') if (logos/(slug+e)).exists()),None)
        if not f: missing.append(name); continue
        mime='image/svg+xml' if f.suffix=='.svg' else 'image/png'
        data=base64.b64encode(f.read_bytes()).decode()
        available.append((name,'data:'+mime+';base64,'+data))
    if not available: continue
    gaps=[135,178,125,160,145,190]; positions=[]; width=0
    for j,item in enumerate(available): positions.append(width); width+=gaps[(j+i)%len(gaps)]
    parts.append(f'<g transform="translate(0 {17+i*88})"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="{-width} 0" dur="{width/[33,25,40,29][i]:.3f}s" begin="-{[0,7,13,4][i]}s" repeatCount="indefinite"/>')
    for k in range(900//width+3):
        for x,(name,data) in zip(positions,available):
            parts.append(f'<g><title>{html.escape(name)}</title><image x="{x+k*width+25}" y="0" width="70" height="56" preserveAspectRatio="xMidYMid meet" xlink:href="{data}"/></g>')
    parts.append('</g></g>')
parts.append('<rect width="900" height="360" rx="12" fill="url(#fade)" pointer-events="none"/></svg>')
if missing:
    print('Missing originals (not substituted):', ', '.join(missing))
    print('Add verified SVG or PNG files to assets/logos using logo-manifest.json filenames, then rerun.')
    if not any((logos/(s+e)).exists() for s in manifest.values() for e in ('.svg','.png')): raise SystemExit(1)
output=ROOT/'assets/tool-marquee.svg'; output.write_text(''.join(parts)); ET.parse(output)
print('Created',output)
