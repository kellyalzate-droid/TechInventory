# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['desktop/main.py'],
    pathex=['desktop'],
    binaries=[],
    datas=[],
    hiddenimports=['mysql.connector', 'mysql.connector.plugins.mysql_native_password', 'mysql.connector.plugins.caching_sha2_password', 'mysql.connector.plugins.sha256_password'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='TechInventoryDesktop',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='TechInventoryDesktop',
)
