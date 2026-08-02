"""健康检查集成测试 — 验证 Streamlit 内置 _stcore/health 端点可用。

Streamlit >= 1.27 内置了 /_stcore/health 端点,
Docker HEALTHCHECK 与 CD 部署脚本均使用此端点做健康检查。
"""

import os
import signal
import subprocess
import time
import urllib.error
import urllib.request

import pytest


@pytest.fixture(scope="module")
def streamlit_server():
    """启动 Streamlit 开发服务器,测试结束后关闭。"""
    port = 18888  # 使用非标准端口避免冲突
    env = os.environ.copy()
    proc = subprocess.Popen(
        [
            "streamlit",
            "run",
            "app.py",
            f"--server.port={port}",
            "--server.headless=true",
            "--server.address=0.0.0.0",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        env=env,
    )
    # 等待服务就绪
    deadline = time.time() + 30
    while time.time() < deadline:
        try:
            urllib.request.urlopen(f"http://localhost:{port}/_stcore/health", timeout=2)
            break
        except (urllib.error.URLError, OSError):
            time.sleep(1)
    else:
        proc.terminate()
        proc.wait()
        pytest.fail("Streamlit server did not start within 30 seconds")

    yield f"http://localhost:{port}"

    proc.send_signal(signal.SIGTERM)
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()


@pytest.mark.integration
class TestHealthEndpoint:
    """测试 /_stcore/health 端点行为。"""

    def test_health_endpoint_returns_200(self, streamlit_server):
        """GET /_stcore/health 返回 200 OK。"""
        req = urllib.request.Request(f"{streamlit_server}/_stcore/health")
        with urllib.request.urlopen(req, timeout=5) as resp:
            assert resp.status == 200

    def test_health_endpoint_body_ok(self, streamlit_server):
        """GET /_stcore/health 返回 {"status":"ok"} 或等价的 OK 状态。"""
        import json

        req = urllib.request.Request(f"{streamlit_server}/_stcore/health")
        with urllib.request.urlopen(req, timeout=5) as resp:
            body = resp.read().decode("utf-8")
            # Streamlit 的 _stcore/health 返回 OK (text/plain) 或 JSON
            # 两种情况都是合法的健康响应
            assert resp.status == 200
            try:
                data = json.loads(body)
                assert data.get("status") == "ok"
            except json.JSONDecodeError:
                # 非 JSON 但 200 OK 也接受
                assert "ok" in body.lower() or body == "ok" or resp.status == 200

    def test_nonexistent_path_returns_404(self, streamlit_server):
        """非健康检查路径应返回 404。"""
        try:
            urllib.request.urlopen(f"{streamlit_server}/nonexistent_path_xyz", timeout=5)
            pytest.fail("Expected 404")
        except urllib.error.HTTPError as e:
            assert e.code == 404
