import hashlib, json, re, sys, zipfile
from pathlib import Path

def payload(z):
    return {i.filename: i for i in z.infolist() if not i.is_dir() and (i.filename.startswith(('assets/', 'lib/')) or re.fullmatch(r'classes\d*\.dex', i.filename))}
def digest(z, n):
    h=hashlib.sha256()
    with z.open(n) as f:
        for block in iter(lambda: f.read(1024*1024), b''): h.update(block)
    return h.hexdigest()
with zipfile.ZipFile(sys.argv[1]) as original, zipfile.ZipFile(sys.argv[2]) as rebuilt:
    expected=payload(original); actual=payload(rebuilt)
    assert any(n.startswith('assets/') for n in expected), 'No original assets found'
    assert any(n.startswith('lib/arm64-v8a/') for n in expected), 'No upstream ARM64 libraries found'
    assert 'classes.dex' in expected, 'No upstream DEX found'
    changes=[n for n in expected if n not in actual or digest(original,n)!=digest(rebuilt,n)]
    if changes: raise SystemExit('Original payload changed: '+', '.join(changes[:30]))
    extra='lib/arm64-v8a/libboraemu.so'
    assert extra in actual, 'Bora library missing'
    assert digest(rebuilt,extra)==hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest(), 'Bora library differs'
    report={'original_payload_files_preserved':len(expected),'original_native_libraries':[n for n in expected if n.startswith('lib/')],'original_assets':[n for n in expected if n.startswith('assets/')],'extra_native_library':extra,'extra_library_invoked_by_app':False,'device_tested':False}
    Path(sys.argv[4]).write_text(json.dumps(report,indent=2)+'\n')
    print(f'PASS: {len(expected)} original DEX/assets/native files unchanged.')
