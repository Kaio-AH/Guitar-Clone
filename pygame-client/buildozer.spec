[app]

# (str) Title of your application
title = Guitar Clone

# (str) Package name
package.name = guitarclone

# (str) Package domain (needed for android/ios packaging)
package.domain = org.guitarclone

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,jpeg,ttf,ogg,wav,json

# (list) Source files/dirs to exclude
source.exclude_dirs = __pycache__, .venv, build, dist, .git, .buildozer, bin, p4a-recipes

# (str) Application versioning (method 1)
version = 3.2.0

# (list) Application requirements
# Fase 0: apenas demo offline + UI. Spotify/YouTube/analise entram na Fase 2.
# `requests` fica de fora: os modulos que o usam fazem import tardio, e a demo
# nao acessa a rede. Isso tambem evita wheels nativas Android no build.
requirements = python3,pygame

# (str) Directory with local python-for-android recipes (patches included).
p4a.local_recipes = ./p4a-recipes

# (str) Presplash background color
presplash.color = #0b0c15

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = landscape

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 1

# (list) Permissions
android.permissions = INTERNET

# (int) Target Android API
android.api = 34

# (int) Minimum API your APK will support.
android.minapi = 24

# (int) Android NDK API to use (Android platform to target for native code).
android.ndk_api = 24

# (str) Android architectures to build for.
android.archs = arm64-v8a

# (bool) Automatically accept the Android SDK licenses.
android.accept_sdk_license = True

# (bool) Allow the app to be backed up
android.allow_backup = False

# (str) Release artifact type (apk or aab)
android.release_artifact = apk

# (str) Android logcat filters to use
android.logcat_filters = *:S python:D

# (str) android:debuggable manifest value
android.debug_artifact = apk

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 0
