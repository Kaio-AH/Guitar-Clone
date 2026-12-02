"""Camada de plataforma: isola o que muda entre desktop e Android.

Concentra deteccao de plataforma, diretorio de dados, criacao da janela,
tamanho do buffer de audio e a tecla "voltar" do Android. Nao importa
pygame no topo para poder ser usado por scripts de build.
"""
from __future__ import annotations

import os
import sys


def _is_android() -> bool:
    if sys.platform == "android" or sys.platform.startswith("android"):
        return True
    # python-for-android exporta estas variaveis antes de rodar o main.py.
    return bool(os.environ.get("ANDROID_ARGUMENT") or os.environ.get("ANDROID_PRIVATE"))


IS_ANDROID = _is_android()
IS_WINDOWS = os.name == "nt" and not IS_ANDROID


def user_data_root() -> str:
    """Raiz onde o jogo grava cache, .env e crash.log."""
    if IS_ANDROID:
        root = os.environ.get("ANDROID_PRIVATE") or os.path.expanduser("~")
    elif IS_WINDOWS:
        root = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    else:
        root = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(root, "GuitarClone")


def apply_environment() -> None:
    """Variaveis que precisam existir antes de pygame.init()."""
    if not IS_ANDROID:
        return
    # Entrega o botao voltar como K_AC_BACK em vez de fechar o app de imediato.
    os.environ.setdefault("SDL_ANDROID_TRAP_BACK_BUTTON", "1")


def mixer_buffer_size() -> int:
    # Android tem menos folga de audio: buffer maior reduz estalos.
    return 2048 if IS_ANDROID else 512


def create_screen(width: int, height: int, headless: bool = False):
    """Cria a superficie principal mantendo as coordenadas logicas 1280x720."""
    import pygame

    if headless:
        return pygame.display.set_mode((width, height))

    if IS_ANDROID:
        # SCALED mantem o desenho em 1280x720 e deixa o SDL ajustar ao aparelho.
        for flags in (pygame.FULLSCREEN | pygame.SCALED, pygame.FULLSCREEN):
            try:
                return pygame.display.set_mode((width, height), flags)
            except pygame.error:
                continue
        raise pygame.error("Nao foi possivel criar a tela no Android.")

    for flags in (pygame.RESIZABLE | pygame.SCALED, pygame.RESIZABLE, 0):
        try:
            return pygame.display.set_mode((width, height), flags)
        except pygame.error:
            continue
    raise pygame.error("Nao foi possivel criar a janela.")


def back_key() -> int:
    """Codigo da tecla "voltar" do Android (ou -1 no desktop)."""
    import pygame

    return getattr(pygame, "K_AC_BACK", -1)
