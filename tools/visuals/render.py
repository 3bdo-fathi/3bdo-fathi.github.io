"""Render HTML templates to PNG with headless Chromium (via the DevTools protocol).

One browser is started per run; each job calls a JS `render(data)` function that
the template defines, waits for fonts, measures `#frame`, and screenshots exactly
that element. Requires: chromium on PATH, `websocket-client` (python3-websocket).
"""
import base64
import itertools
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.request

import websocket


class Renderer:
    def __init__(self, template_path, port=9441):
        self.port = port
        self.profile = tempfile.mkdtemp(prefix="visuals-chromium-")
        binary = shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("google-chrome")
        if not binary:
            raise SystemExit("chromium not found on PATH")
        self.proc = subprocess.Popen(
            [binary, "--headless=new", "--no-sandbox", "--hide-scrollbars",
             f"--remote-debugging-port={port}", f"--user-data-dir={self.profile}",
             "--allow-file-access-from-files", "--force-color-profile=srgb",
             "--window-size=1600,1200", "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tabs = None
        for _ in range(100):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json"))
                break
            except Exception:
                time.sleep(0.1)
        if tabs is None:
            raise SystemExit("could not connect to chromium")
        page = next(t for t in tabs if t["type"] == "page")
        self.ws = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=120)
        self.ids = itertools.count(1)
        self.call("Page.enable")
        self.call("Runtime.enable")
        self.call("Page.navigate", url="file://" + os.path.abspath(template_path))
        self.wait_for("typeof window.render === 'function'")

    def call(self, method, **params):
        i = next(self.ids)
        self.ws.send(json.dumps({"id": i, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == i:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})

    def eval(self, expression):
        r = self.call("Runtime.evaluate", expression=expression, awaitPromise=True, returnByValue=True)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", r["exceptionDetails"]))
        return r.get("result", {}).get("value")

    def wait_for(self, expression, timeout=20):
        end = time.time() + timeout
        while time.time() < end:
            try:
                if self.eval(expression):
                    return
            except Exception:
                pass
            time.sleep(0.1)
        raise TimeoutError(expression)

    def render(self, data, out_path, scale=1.0):
        """Fill the template with `data`, then save #frame as a PNG."""
        box = self.eval(
            "(async () => { await window.render(%s); await document.fonts.ready;"
            " await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));"
            " const r = document.getElementById('frame').getBoundingClientRect();"
            " return {x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height}; })()" % json.dumps(data))
        self.call("Emulation.setDeviceMetricsOverride", width=int(max(1600, box["w"] + 40)),
                  height=int(max(1200, box["h"] + 40)), deviceScaleFactor=1, mobile=False)
        shot = self.call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                         clip={"x": box["x"], "y": box["y"], "width": box["w"], "height": box["h"], "scale": scale})
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "wb") as fh:
            fh.write(base64.b64decode(shot["data"]))
        return box

    def close(self):
        try:
            self.ws.close()
        finally:
            self.proc.terminate()
            shutil.rmtree(self.profile, ignore_errors=True)
