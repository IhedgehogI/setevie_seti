from pathlib import Path


class Sandbox:
    """
    Ограничивает доступ ко всем путям единственным каталогом рабочего пространства.
    Любой пользовательский путь, разрешающийся за пределами рабочего пространства,
    вызывает PermissionError. Это блокирует атаки обхода каталогов, например
    '../secret.txt' или абсолютные пути вроде '/etc/passwd'.
    """

    def __init__(self, workspace: Path) -> None:
        # resolve() преобразует путь в абсолютный и устраняет '..' и символические ссылки.
        self.workspace: Path = workspace.resolve()
        # Создать рабочее пространство, если оно ещё не существует.
        self.workspace.mkdir(parents=True, exist_ok=True)

    def resolve_inside(self, user_path: str) -> Path:
        """
        Присоединяет user_path к рабочему пространству и разрешает результат.
        Возвращает разрешённый Path, если он находится внутри рабочего пространства.
        Вызывает PermissionError, если он находится снаружи.
        """
        candidate: Path = (self.workspace / user_path).resolve()

        # Путь «находится внутри» рабочего пространства, если рабочее пространство является
        # одним из его предков, либо если кандидат И ЕСТЬ само рабочее пространство.
        if candidate == self.workspace or self.workspace in candidate.parents:
            return candidate

        raise PermissionError(
            f"Access denied: '{user_path}' resolves outside the workspace."
        )
