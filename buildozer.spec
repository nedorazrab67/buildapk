[app]

# Название приложения
title = Kivy Calculator
package.name = kivycalc
package.domain = org.test

# 🔑 Откуда брать исходники (это и не хватало)
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas

version = 1.0

# 🔑 Зависимости для KivyMD 2.0.0
requirements = python3,kivy,https://github.com/kivymd/KivyMD/archive/master.zip,materialyoucolor==3.0.3,materialshapes,pycairo,pillow,exceptiongroup,asyncgui,asynckivy,android

orientation = portrait
fullscreen = 1

# Android API (можно оставить по умолчанию)
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Разрешения (для калькулятора не нужны)
android.permissions =

# Не включать лишнее
android.allow_backup = True