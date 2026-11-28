#!/usr/bin/env python3
"""Test unpublished Linux runtime changes through the SAT1 adapter."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", required=True, type=Path, help="shared Linux Satellite checkout")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
source = args.source.resolve()
if not (source / "linux_voice_assistant/wake_audio_stream.py").is_file():
    parser.error("source must contain the shared wake audio implementation")
env = dict(os.environ)
env["PYTHONPATH"] = os.pathsep.join((str(source), str(root / "src"), env.get("PYTHONPATH", "")))
env["TATER_REQUIRE_WAKE_AUDIO_STREAMING"] = "1"
subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_shared_runtime.py"],
               cwd=root, env=env, check=True)
print("SAT1 adapter passes against the local shared runtime. Production release pins are unchanged.")
