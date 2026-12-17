import json
import sys

from . import __version__
from .core import DEMO, grafico_svg, guide
from .web import serve


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 >= len(args) or args[i + 1] not in ("en", "pt", "es"):
            print("invalid --lang, use en|pt|es", file=sys.stderr)
            return 2
        del args[i:i + 2]
    cmd = args[0] if args else "help"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1046 {__version__}")
        elif cmd == "demo":
            print(json.dumps(guide(DEMO), indent=2, ensure_ascii=False))
        elif cmd in ("guide", "guiar"):
            if len(args) < 2:
                print("usage: ara1046 guide <file.json>", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(guide(json.load(fh)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg())
            print(f"wrote {path}")
        elif cmd == "serve":
            serve()
        else:
            print("Usage: ara1046 [--lang en|pt|es] <demo|guide <file.json>|grafico [path]|serve|--version>")
            return 0 if cmd == "help" else 2
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
