from config_loader import load_config
from safe_paths import Sandbox
from file_ops import FileOps

HELP = """
Commands:
  put  <file> <text>   Write text to a file (creates the file if absent)
  read <file>          Print the contents of a file
  copy <src> <dst>     Copy src to dst
  move <src> <dst>     Move (rename) src to dst
  del  <file>          Delete a file  (only if allow_delete = true in config)
  help                 Show this message
  exit                 Quit the file manager
"""



def main() -> None:
    cfg = load_config("config.json")
    sb  = Sandbox(cfg.workspace)
    ops = FileOps(sb, encoding=cfg.encoding)

    print("Simple File Manager")
    print(f"Workspace : {sb.workspace}")
    print(f"Encoding  : {cfg.encoding}")
    print(f"Delete    : {'enabled' if cfg.allow_delete else 'DISABLED'}")
    print(HELP)

    while True:
        try:
            cmdline = input("fm> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye")
            return

        if not cmdline:
            continue

        parts = cmdline.split(" ", 2)
        cmd   = parts[0].lower()

        try:
            if cmd == "exit":
                print("Goodbye")
                return

            elif cmd == "help":
                print(HELP)

            elif cmd == "put":
                if len(parts) < 2:
                    print("Usage: put <file> <text>")
                    continue
                filename = parts[1]
                text     = parts[2] if len(parts) > 2 else ""
                ops.write_text(filename, text)
                print(f"Saved: {filename}")

            elif cmd == "read":
                if len(parts) < 2:
                    print("Usage: read <file>")
                    continue
                print(ops.read_text(parts[1]))

            elif cmd == "copy":
                if len(parts) < 3:
                    print("Usage: copy <src> <dst>")
                    continue
                _, src, dst = cmdline.split(" ", 2)
                ops.copy_file(src, dst)
                print(f"Copied: {src} -> {dst}")

            elif cmd == "move":
                if len(parts) < 3:
                    print("Usage: move <src> <dst>")
                    continue
                _, src, dst = cmdline.split(" ", 2)
                ops.move(src, dst)
                print(f"Moved: {src} -> {dst}")

            elif cmd == "del":
                if not cfg.allow_delete:
                    print("Delete is disabled (allow_delete = false in config.json).")
                    continue
                if len(parts) < 2:
                    print("Usage: del <file>")
                    continue
                ops.delete_file(parts[1])
                print(f"Deleted: {parts[1]}")

            else:
                print(f"Unknown command: '{cmd}'. Type 'help' for the command list.")

        except PermissionError as e:
            print(f"Security error: {e}")
        except FileNotFoundError as e:
            print(f"File not found: {e}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
