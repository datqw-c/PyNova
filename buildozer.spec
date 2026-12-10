[app]
title = PyNova
package.name = pynova
package.domain = org.datqw
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt
version = 1.0.0
requirements = python3,kivy,pillow
orientation = portrait
fullscreen = 0
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,READ_MEDIA_IMAGES
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
android.build_tools_version = 35.0.0
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
