import argparse
import logging
from downloader import YouTubeBestDownloader


def setup_logging(debug: bool):
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="YouTube downloader (yt-dlp, best quality)"
    )

    parser.add_argument(
        "--url",
        required=True,
        help="YouTube video URL"
    )

    parser.add_argument(
        "--cookie",
        required=True,
        help="Path or URL to cookies.txt"
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )

    return parser.parse_args()


def main():
    args = parse_args()
    setup_logging(args.debug)

    downloader = YouTubeBestDownloader(
        cookie_source=args.cookie,
        log_level=logging.DEBUG if args.debug else logging.INFO
    )

    downloader.download(args.url)


if __name__ == "__main__":
    main()
