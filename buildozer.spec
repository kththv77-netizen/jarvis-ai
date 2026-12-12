[app]

title = Jarvis AI

package.name = jarvisai
package.domain = org.sumaira

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy,requests

orientation = portrait

fullscreen = 1

android.permissions = INTERNET

android.api = 35
android.minapi = 21

android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
