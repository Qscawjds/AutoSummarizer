"""Command-line demo for the NLP Auto Summarizer project."""

import ctypes
import os
import sys


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(CURRENT_DIR, "src")

if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)

from summarizer import summarize


def configure_utf8_console():
    """Force UTF-8 console input and output on Windows terminals."""
    if os.name == "nt":
        # Switch the active Windows console code pages to UTF-8.
        ctypes.windll.kernel32.SetConsoleCP(65001)
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)

    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")


def main():
    """Read Thai text from standard input and print the generated summary."""
    configure_utf8_console()
    print("=== NLP Auto Summarizer Demo ===")
    print("วางข้อความข่าวหรือบทความภาษาไทยหลายย่อหน้า")
    print("พิมพ์ END ในบรรทัดใหม่เมื่อป้อนข้อความเสร็จ")

    lines = []

    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    text = "\n".join(lines).strip()
    summary = summarize(text, ratio=0.35)

    print("\n=== Summary ===")
    print(summary if summary else "ไม่พบข้อความสำหรับสรุป")


if __name__ == "__main__":
    main()
