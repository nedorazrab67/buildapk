[app]

title = Kivy Calculator
package.name = kivycalc
package.domain = org.test

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas

version = 1.0

requirements = python3,kivy,https://github.com/kivymd/KivyMD/archive/master.zip,materialyoucolor==3.0.3,materialshapes,pycairo,pillow,exceptiongroup,asyncgui,asynckivy,android

orientation = portrait
fullscreen = 1

android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# 🔑 Добавьте эту строку — она решает проблему с aidl и build-tools
android.build_tools_version = 33.0.2

android.permissions =
android.allow_backup = True