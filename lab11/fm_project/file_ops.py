import shutil
from pathlib import Path

from safe_paths import Sandbox


class FileOps:
    """
    Предоставляет файловые операции в изолированной среде: чтение, запись, копирование, перемещение, удаление.
    Каждый метод разрешает путь через Sandbox перед выполнением любых операций I/O.
    Операции за пределами рабочего пространства, таким образом, невозможны —
    Sandbox предварительно вызывает PermissionError.
    """

    def __init__(self, sandbox: Sandbox, encoding: str = "utf-8") -> None:
        self.sb = sandbox
        self.encoding = encoding

    def write_text(self, name: str, text: str) -> None:
        """Записывает текст в файл внутри рабочего пространства, создавая родительские каталоги."""
        p = self.sb.resolve_inside(name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding=self.encoding)

    def read_text(self, name: str) -> str:
        """Читает и возвращает текстовое содержимое файла внутри рабочего пространства."""
        p = self.sb.resolve_inside(name)
        return p.read_text(encoding=self.encoding)

    def copy_file(self, src: str, dst: str) -> None:
        """Копирует src в dst внутри рабочего пространства. Создаёт родительские каталоги dst."""
        s = self.sb.resolve_inside(src)
        d = self.sb.resolve_inside(dst)
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(s, d)

    def move(self, src: str, dst: str) -> None:
        """Перемещает (переименовывает) src в dst внутри рабочего пространства."""
        s = self.sb.resolve_inside(src)
        d = self.sb.resolve_inside(dst)
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(s), str(d))

    def delete_file(self, name: str) -> None:
        """Удаляет единственный файл внутри рабочего пространства."""
        p = self.sb.resolve_inside(name)
        p.unlink()
