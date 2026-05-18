#!/usr/bin/env python3
"""
启动 localtunnel 并自动提取公网 URL，写入到 url.txt
用法: python start_tunnel.py <port>
"""
import sys
import subprocess
import re
import time
import os

def main():
    if len(sys.argv) < 2:
        print("用法: python start_tunnel.py <port>")
        sys.exit(1)
    
    port = sys.argv[1]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    url_file = os.path.join(script_dir, f"tunnel_{port}_url.txt")
    
    # 启动 localtunnel
    cmd = ["npx", "localtunnel", "--port", port]
    
    print(f"[启动] 正在启动 localtunnel，端口: {port} ...")
    
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        universal_newlines=True
    )
    
    print(f"[OK] localtunnel 进程已启动 (PID: {proc.pid})")
    print(f"[等待] 正在获取公网 URL...")
    
    url = None
    for line in proc.stdout:
        line = line.strip()
        if not line:
            continue
        print(f"[lt] {line}")
        
        # 匹配 URL: https://xxx.loca.lt
        m = re.search(r'https?://[a-zA-Z0-9\-]+\.loca\.lt', line)
        if m:
            url = m.group(0)
            print(f"\n[成功] 获取到公网 URL: {url}")
            with open(url_file, 'w', encoding='utf-8') as f:
                f.write(url)
            print(f"[保存] URL 已保存到: {url_file}")
            break
    
    if not url:
        print("[错误] 未能获取 URL，请检查 localtunnel 是否安装正确")
        sys.exit(1)
    
    print(f"\n[完成] 隧道已建立: {url} -> localhost:{port}")
    print("[提示] 保持此窗口运行，关闭窗口即断开隧道")
    
    # 保持运行，等待进程结束
    try:
        proc.wait()
    except KeyboardInterrupt:
        print("\n正在关闭隧道...")
        proc.terminate()
        proc.wait()

if __name__ == "__main__":
    main()
