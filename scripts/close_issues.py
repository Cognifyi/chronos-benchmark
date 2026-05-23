#!/usr/bin/env python3
"""
批量关闭已完成的 Issues
"""

import subprocess

# Issue #3-50 已完成
for i in range(3, 51):
    cmd = f'gh issue close {i} --comment "Completed: Implemented as part of ChaosMesh-Sentinel core functionality"'
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error closing issue {i}: {result.stderr}")
