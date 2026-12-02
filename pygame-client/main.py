"""Ponto de entrada do Guitar Clone - PyGame Edition."""
from __future__ import annotations

import os

from platform_layer import IS_ANDROID, IS_WINDOWS, apply_environment


def _enable_dpi_awareness() -> None:
    if not IS_WINDOWS:
        return
    try:
        import ctypes

        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass


def _env_flag(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _parse_desktop_args():
    import argparse

    parser = argparse.ArgumentParser(description="Guitar Clone - PyGame Edition")
    parser.add_argument("--demo", action="store_true", help="Inicia direto na faixa demo (sem backend).")
    parser.add_argument("--backend", default=None, help="URL do backend Flask (padrao: env GUITAR_BACKEND_URL).")
    parser.add_argument("--offline", action="store_true", help="Forca modo offline (mock): sem Spotify/YouTube.")
    parser.add_argument("--headless", action="store_true", help="Modo de teste sem janela (SDL dummy).")
    return parser.parse_args()


def main() -> None:
    apply_environment()

    if IS_ANDROID:
        # No APK nao ha linha de comando: tudo vem de variaveis de ambiente.
        demo = _env_flag("GUITAR_DEMO")
        backend = os.environ.get("GUITAR_BACKEND_URL") or None
        headless = False
        if not backend:
            # Fase 0 (prototipo): sem backend no aparelho, demo e cache local.
            os.environ.setdefault("GUITAR_OFFLINE", "1")
    else:
        args = _parse_desktop_args()
        demo = args.demo
        backend = args.backend
        headless = args.headless
        if headless:
            os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
            os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
        if args.offline:
            os.environ["GUITAR_OFFLINE"] = "1"

    _enable_dpi_awareness()
    from app import App
    from config import BACKEND_URL

    app = App(demo=demo, backend_url=backend or BACKEND_URL, headless=headless)
    app.run()


if __name__ == "__main__":
    main()
