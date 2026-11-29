# === Stage 76: Add graceful keyboard interrupt handling in the CLI entry point ===
# Project: PartsBin
import signal

def handle_sigint(signum, frame):
    print("\nPartsBin: interrupted. Exiting.")
    sys.exit(0)

try:
    signal.signal(signal.SIGINT, handle_sigint)
except (ValueError, OSError):
    pass
