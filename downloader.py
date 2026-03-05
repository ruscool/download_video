import os
import logging
import tempfile
import urllib.request
from yt_dlp import YoutubeDL


class YouTubeBestDownloader:
    def __init__(self, cookie_source: str, log_level=logging.INFO):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.setLevel(log_level)

        self.cookiefile = self._prepare_cookiefile(cookie_source)

    def _prepare_cookiefile(self, source: str) -> str:
        """
        Принимает путь или URL.
        Если URL — скачивает cookies во временный файл.
        """
        if source.startswith("http://") or source.startswith("https://"):
            self.logger.info("Downloading cookies from URL")
            tmp = tempfile.NamedTemporaryFile(
                delete=False, suffix=".txt"
            )
            urllib.request.urlretrieve(source, tmp.name)
            self.logger.info("Cookies saved to %s", tmp.name)
            return tmp.name

        path = os.path.expanduser(source)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Cookie file not found: {path}")

        self.logger.info("Using cookie file: %s", path)
        return path

    def download(self, url: str):
        format_selector = "bestvideo+bestaudio/best"

        self.logger.info("Starting download")
        self.logger.info("URL: %s", url)
        self.logger.info("Format: %s", format_selector)

        ydl_opts = {
            "cookiefile": self.cookiefile,
            "format": format_selector,
            "merge_output_format": "mp4",
            "outtmpl": "%(title)s.%(ext)s",
            "quiet": False,
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        self.logger.info("Download completed")
