import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    workspace: Path       # абсолютный или относительный путь к изолированной папке
    start_dir: str = "."  # начальный подкаталог внутри рабочего пространства
    encoding: str = "utf-8"
    allow_delete: bool = True



def load_config(path: str = "config.json") -> AppConfig:
    """
    Читает config.json из текущего рабочего каталога и возвращает AppConfig.
    Вызывает FileNotFoundError, если файл отсутствует.
    Вызывает ValueError, если обязательное поле 'workspace' отсутствует.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(
            f"Config file not found: '{path}'. "
            f"Run this script from the fm_project directory."
        )

    data = json.loads(p.read_text(encoding="utf-8"))
    if "workspace" not in data:
        raise ValueError("config.json must contain the field 'workspace'.")

    return AppConfig(
        workspace=Path(data["workspace"]),
        start_dir=data.get("start_dir", "."),
        encoding=data.get("encoding", "utf-8"),
        allow_delete=bool(data.get("allow_delete", True)),
    )
