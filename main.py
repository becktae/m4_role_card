"""
Device Test Triage Multi-Agent Pipeline — Entry Point
------------------------------------------------------
사용법:
  python main.py                         # 내장 샘플 diff로 실행
  python main.py --diff path/to/diff.txt # 파일에서 diff 로드
  python main.py --diff-text "..."       # 텍스트로 직접 전달
"""

import argparse
import os
import sys
from dotenv import load_dotenv

load_dotenv()

# LLM API Key 검증
if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
    print("[ERROR] OPENAI_API_KEY 또는 ANTHROPIC_API_KEY 환경변수를 설정하세요.")
    print("        .env.example 파일을 참고하여 .env 파일을 생성하세요.")
    sys.exit(1)

from crew import run  # noqa: E402 — load_dotenv 이후 import

SAMPLE_DIFF = """\
diff --git a/src/audio/AudioManager.java b/src/audio/AudioManager.java
index a1b2c3d..e4f5g6h 100644
--- a/src/audio/AudioManager.java
+++ b/src/audio/AudioManager.java
@@ -139,7 +139,12 @@ public class AudioManager {
     public void setVolume(int streamType, int volume) {
-        mAudioService.setStreamVolume(streamType, volume, 0);
+        AudioAttributes attrs = buildAudioAttributes(streamType);
+        mAudioManager.setStreamVolume(streamType, volume, AudioManager.FLAG_SHOW_UI);
     }

diff --git a/src/bluetooth/BluetoothController.kt b/src/bluetooth/BluetoothController.kt
index h7i8j9k..l0m1n2o 100644
--- a/src/bluetooth/BluetoothController.kt
+++ b/src/bluetooth/BluetoothController.kt
@@ -85,6 +85,9 @@ class BluetoothController {
     fun startDiscovery() {
+        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
+            // BLUETOOTH_SCAN 권한 확인 필요
+        }
         bluetoothAdapter.startDiscovery()
     }
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Device Test Triage Multi-Agent Pipeline")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--diff", metavar="FILE", help="분석할 diff 파일 경로")
    group.add_argument("--diff-text", metavar="TEXT", help="분석할 diff 텍스트")
    return parser.parse_args()


def load_diff(args: argparse.Namespace) -> str:
    if args.diff:
        with open(args.diff, "r", encoding="utf-8") as f:
            return f.read()
    if args.diff_text:
        return args.diff_text
    print("[INFO] diff 미지정 — 내장 샘플 diff를 사용합니다.\n")
    return SAMPLE_DIFF


def main() -> None:
    args = parse_args()
    source_diff = load_diff(args)

    print("=" * 60)
    print("  Device Test Triage Multi-Agent Pipeline 시작")
    print("=" * 60)
    print(f"[분석 대상 diff]\n{source_diff[:300]}{'...' if len(source_diff) > 300 else ''}\n")

    result = run(source_diff)

    print("\n" + "=" * 60)
    print("  파이프라인 완료")
    print("=" * 60)
    print(result)
    out = os.getenv("OUTPUT_DIR", "output")
    print(f"\n[산출물] {out}/report.md, {out}/dashboard.html 확인")


if __name__ == "__main__":
    main()
