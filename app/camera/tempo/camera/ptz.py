"""Pan/tilt control over ONVIF (Tapo ONVIF port 2020). Needs: pip install onvif-zeep"""
import threading
import time


class TapoPTZ:
    def __init__(self, ip, user, pwd, port=2020):
        self.ok = False
        try:
            from onvif import ONVIFCamera
            cam = ONVIFCamera(ip, port, user, pwd)
            media = cam.create_media_service()
            self.ptz = cam.create_ptz_service()
            self.token = media.GetProfiles()[0].token
            self.ok = True
            print("PTZ ready: arrow keys (or W/A/S/D) move the camera.")
        except Exception as e:
            print(f"PTZ not available ({e}). Video still works.")

    def move(self, x, y, seconds=0.4, speed=0.5):
        """x: -1 left / +1 right, y: -1 down / +1 up. Non-blocking."""
        if not self.ok:
            return

        def _go():
            try:
                req = self.ptz.create_type("ContinuousMove")
                req.ProfileToken = self.token
                req.Velocity = {"PanTilt": {"x": x * speed, "y": y * speed}}
                self.ptz.ContinuousMove(req)
                time.sleep(seconds)
                self.ptz.Stop({"ProfileToken": self.token, "PanTilt": True, "Zoom": False})
            except Exception as e:
                print(f"PTZ move failed: {e}")

        threading.Thread(target=_go, daemon=True).start()
