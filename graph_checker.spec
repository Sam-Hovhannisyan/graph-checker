# PyInstaller build definition. Run: pyinstaller graph_checker.spec
import sys

datas = [("examples", "examples"), ("example.json", ".")]

a = Analysis(["graph_check.py"], datas=datas, hiddenimports=["tkinter"])
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="GraphChecker",
    console=False,
    upx=False,
)

if sys.platform == "darwin":
    app = BUNDLE(exe, name="GraphChecker.app", bundle_identifier="am.graphchecker.app")
