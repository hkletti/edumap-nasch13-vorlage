import sys, pathlib, importlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
for m in sys.argv[1:] or sorted(p.stem for p in pathlib.Path(__file__).parent.glob('u[0-9].py')):
    importlib.import_module(m).build()
print('generiert')
