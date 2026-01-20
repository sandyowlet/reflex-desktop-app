# ruff: noqa
# type: ignore
from PyInstaller.utils.hooks import collect_data_files

APP_NAME = "my-app"
ICON_FILE = "assets/favicon.ico"

datas = [
    ("./static", "./static"),
    (".env.prod", "."),
    ("rxconfig.py", "."),
]

binaries = [
    (".venv/Scripts/granian.exe", "."),
]

# Remove the comments to include the hidden imports

hidden_imports = [
    "rxconfig",
    "app",
    # "reflex.components.lucide",
    # "reflex.components.core",
    # "reflex.components.datadisplay",
    # "reflex.components.gridjs",
    # "reflex.components.markdown",
    # "reflex.components.moment",
    # "reflex.components.plotly",
    # "reflex.components.radix",
    # "reflex.components.react_player",
    # "reflex.components.react_router",
    # "reflex.components.sonner",
    # "reflex.components.el",
    "reflex.components.base",
    # "reflex.components.recharts",
]

hidden_imports += [
    "reflex.components.base.body",
    "reflex.components.base.document",
    "reflex.components.base.fragment",
    "reflex.components.base.error_boundary",
    "reflex.components.base.link",
    "reflex.components.base.script",
    "reflex.components.base.meta",
]

a = Analysis(
    ["app/run_prod.py"],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hidden_imports,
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
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=ICON_FILE,
    contents_directory=".",
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name=APP_NAME,
)
