from config_loader import load_config
from safe_paths import Sandbox
from file_ops import FileOps

cfg = load_config("config.json")
sb  = Sandbox(cfg.workspace)
ops = FileOps(sb, encoding=cfg.encoding)

# Запись
ops.write_text("note.txt", "Hello File Manager")
print("WRITE  -> note.txt created")

# Чтение
content = ops.read_text("note.txt")
print("READ   ->", content)

# Копирование
ops.copy_file("note.txt", "note_copy.txt")
print("COPY   -> note_copy.txt created")
print("       ->", ops.read_text("note_copy.txt"))

# Перемещение в подкаталог
ops.move("note_copy.txt", "docs/moved.txt")
print("MOVE   -> docs/moved.txt")
print("       ->", ops.read_text("docs/moved.txt"))

# Удаление
if cfg.allow_delete:
    ops.delete_file("note.txt")
    print("DELETE -> note.txt removed")
else:
    print("DELETE -> disabled by config (allow_delete = false)")
