import sys
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

root, logo = map(Path, sys.argv[1:3])
ns = 'http://schemas.android.com/apk/res/android'
a = lambda k: '{'+ns+'}'+k
ET.register_namespace('android', ns)
manifest = root/'AndroidManifest.xml'
# Preserve namespace declarations used by upstream (including tools if present).
for _, (prefix, uri) in ET.iterparse(manifest, events=('start-ns',)):
    if prefix and not prefix.startswith('ns'):
        ET.register_namespace(prefix, uri)
tree = ET.parse(manifest)
app = tree.getroot().find('application')
if app is None: raise RuntimeError('No application element')
label = 'GTA 6 Mobile - Fan Launcher'
app.set(a('label'), label)
app.set(a('icon'), '@drawable/bora_gta6_mobile_icon')
app.set(a('roundIcon'), '@drawable/bora_gta6_mobile_icon')
launchers = 0
for el in app:
    if el.tag not in ('activity', 'activity-alias'): continue
    for f in el.findall('intent-filter'):
        if any(x.get(a('name')) == 'android.intent.action.MAIN' for x in f.findall('action')) and any(x.get(a('name')) == 'android.intent.category.LAUNCHER' for x in f.findall('category')):
            el.set(a('label'), label)
            el.set(a('icon'), '@drawable/bora_gta6_mobile_icon')
            launchers += 1
            break
if not launchers: raise RuntimeError('No launcher activity found')
draw = root/'res'/'drawable-nodpi'; draw.mkdir(parents=True, exist_ok=True)
shutil.copyfile(logo, draw/'bora_gta6_mobile_icon.png')
tree.write(manifest, encoding='utf-8', xml_declaration=True)
print(f'Branded {launchers} launcher entry point(s); upstream package ID unchanged.')
