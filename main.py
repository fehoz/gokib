"""gokib: compact http utility for mime sniff (python)"""
import sys

def run(args: list[str]) -> int:
    print("gokib: mime-sniff ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
