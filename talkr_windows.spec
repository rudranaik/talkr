# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Talkr Windows application
Builds a standalone Windows executable
"""

import sys
import os
from PyInstaller.utils.hooks import collect_all

block_cipher = None

# Collect all data files from packages that need them
datas = []
binaries = []
hiddenimports = []

# Collect pystray resources
tmp_ret = collect_all('pystray')
datas += tmp_ret[0]
binaries += tmp_ret[1]
hiddenimports += tmp_ret[2]

# Collect PIL/Pillow resources
tmp_ret = collect_all('PIL')
datas += tmp_ret[0]
binaries += tmp_ret[1]
hiddenimports += tmp_ret[2]

# Add src directory
datas += [('src', 'src')]

a = Analysis(
    ['talkr_app_windows.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=[
        'pystray._win32',
        'PIL._tkinter_finder',
        'sqlite3',
        'threading',
        'subprocess',
        'json',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
    ] + hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'rumps',  # macOS only
        'py2app',  # macOS only
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Talkr',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,  # Set to True to see console output for debugging
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add icon file path here if you have one (.ico file)
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Talkr',
)
