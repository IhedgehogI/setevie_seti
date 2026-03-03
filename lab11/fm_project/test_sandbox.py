from config_loader import load_config
from safe_paths import Sandbox

cfg = load_config("config.json")
sb = Sandbox(cfg.workspace)

test_paths = [
    "notes.txt",         # внутри рабочего пространства   должен быть разрешён
    "folder/a.txt",      # внутри подкаталога рабочего пространства   разрешён
    "../secret.txt",     # на один уровень выше рабочего пространства   должен быть заблокирован
    "/etc/passwd",       # абсолютный путь за пределами рабочего пространства   должен быть заблокирован
]

print(f"Workspace: {sb.workspace}\n")
for path in test_paths:
    try:
        resolved = sb.resolve_inside(path)
        print(f"  OK      '{path}'\n          -> {resolved}")
    except PermissionError as e:
        print(f"  BLOCKED '{path}'\n          -> {e}")
