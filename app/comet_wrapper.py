"""
Comet CLI wrapper for browser automation
Handles automated interactions with various AI services
"""

import subprocess
import os
import time
from typing import Optional, List

class CometWrapper:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.comet_cli = "./comet-cli"
        
    def _run_comet(self, args: List[str]) -> subprocess.CompletedProcess:
        """Run comet CLI with given arguments"""
        cmd = [self.comet_cli] + args
        if self.headless:
            cmd.append("--headless")
        
        return subprocess.run(cmd, capture_output=True, text=True)
    
    def navigate(self, url: str, wait: int = 5) -> bool:
        """Navigate to a URL"""
        try:
            result = self._run_comet([
                "--goto", url,
                "--wait", str(wait)
            ])
            return result.returncode == 0
        except Exception as e:
            print(f"Navigation error: {e}")
            return False
    
    def login(self, service: str, username: str, password: str) -> bool:
        """Login to a service"""
        try:
            if service.lower() == "leonardo":
                return self._run_comet([
                    "--goto", "https://leonardo.ai",
                    "--login-user", username,
                    "--login-pass", password,
                    "--wait", "3"
                ]).returncode == 0
            elif service.lower() == "elevenlabs":
                return self._run_comet([
                    "--goto", "https://elevenlabs.io",
                    "--login-user", username,
                    "--login-pass", password,
                    "--wait", "3"
                ]).returncode == 0
            return False
        except Exception as e:
            print(f"Login error: {e}")
            return False
    
    def type_text(self, selector: str, text: str) -> bool:
        """Type text into a selector"""
        try:
            return self._run_comet([
                "--type", selector, text
            ]).returncode == 0
        except Exception as e:
            print(f"Type text error: {e}")
            return False
    
    def click(self, selector: str) -> bool:
        """Click on an element"""
        try:
            return self._run_comet([
                "--click", selector
            ]).returncode == 0
        except Exception as e:
            print(f"Click error: {e}")
            return False
    
    def wait(self, seconds: int) -> None:
        """Wait for specified seconds"""
        time.sleep(seconds)
    
    def download_image(self, selector: str, output_path: str) -> bool:
        """Download image from selector"""
        try:
            return self._run_comet([
                "--download", selector, output_path
            ]).returncode == 0
        except Exception as e:
            print(f"Download image error: {e}")
            return False
    
    def download_video(self, selector: str, output_path: str) -> bool:
        """Download video from selector"""
        try:
            return self._run_comet([
                "--download-video", selector, output_path
            ]).returncode == 0
        except Exception as e:
            print(f"Download video error: {e}")
            return False
    
    def download_audio(self, selector: str, output_path: str) -> bool:
        """Download audio from selector"""
        try:
            return self._run_comet([
                "--download-audio", selector, output_path
            ]).returncode == 0
        except Exception as e:
            print(f"Download audio error: {e}")
            return False

# Global instance
comet = CometWrapper()