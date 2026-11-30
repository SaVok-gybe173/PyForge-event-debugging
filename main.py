from PyForge.easel.platform import is_android
if is_android():
    try:
        from PyForge.mobile.android import mActivity
        from PyForge.mobile.jnius import autoclass
        print("Удачный импорт")
    except Exception as e:
        print(f"ОШИБКА ПРИ ИМПОРТЕ {e}")
else:
    import sys
    print(f"Платформа {sys.platform}")
    mActivity = autoclass = None

from PyForge.mobile.android_orientation import SDL_ORIENTATION_LANDSCAPE_LEFT, SDL_ORIENTATION_LANDSCAPE_RIGHT, SDL_ORIENTATION_PORTRAIT
from PyForge import init, getInitializedDevices


import sdl2
import os

from src.main import main

if __name__ == '__main__':
    init()
    if not getInitializedDevices(sdl2.SDL_INIT_VIDEO):
        sys.exit(1)
    
    # Устанавливаем подсказку ДО инициализации SDL
    # указывает как разместить окно
    sdl2.SDL_SetHint(sdl2.SDL_HINT_ORIENTATIONS, SDL_ORIENTATION_PORTRAIT)
    #sdl2.SDL_SetHint(sdl2.SDL_HINT_ORIENTATIONS, SDL_ORIENTATION_LANDSCAPE_LEFT + b' ' + SDL_ORIENTATION_LANDSCAPE_RIGHT) # ландшафтная ориентация


    # Пользователь может повернуть телефон, и экран приложения повернётся вместе с ним (сработает автоповорот).
    # Если пользователь выключил автоповорот в шторке уведомлений, приложение послушно останется в той ориентации, которую он выбрал, и не будет дёргаться.
    try:
        if is_android():
            ActivityInfo = autoclass('android.content.pm.ActivityInfo')
            # Разрешает поворот во все 4 стороны, но уважает блокировку пользователя
            mActivity.setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_FULL_USER)
            print("Удачное использование")
    except Exception as e:
        print("ОШИБКА ПРИ ИСПОЛЬЗОВАНИИ {e}")
    
    main(os.path.dirname(os.path.abspath(__file__)))