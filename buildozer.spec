[app]

title = EcoReporta

package.name = ecoreporta
package.domain = org.uagrm

source.dir = .

source.include_exts = py,png,jpg,jpeg,kv

version = 1.0


requirements = python3,kivy,requests,plyer,geopy


orientation = portrait

fullscreen = 0

icon.filename = icono.png


android.api = 33
android.minapi = 21
android.ndk = 25b

android.archs = arm64-v8a, armeabi-v7a


android.permissions = INTERNET,ACCESS_FINE_LOCATION,ACCESS_COARSE_LOCATION


android.allow_backup = True

android.debug_artifact = apk


android.add_assets = assets


[buildozer]

log_level = 2

warn_on_root = 1