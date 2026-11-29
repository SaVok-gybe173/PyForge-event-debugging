from PyForge.mobile.android_orientation import SDL_ORIENTATION_LANDSCAPE_LEFT, SDL_ORIENTATION_LANDSCAPE_RIGHT
from PyForge import init

import sdl2
import os

from src.main import main

if __name__ == '__main__':
    init()
    # Устанавливаем подсказку ДО инициализации SDL
    # Разрешаем только ландшафтные ориентации (влево и вправо)
    # Список значений разделяется пробелом
    sdl2.SDL_SetHint(sdl2.SDL_HINT_ORIENTATIONS, SDL_ORIENTATION_LANDSCAPE_LEFT + b' ' + SDL_ORIENTATION_LANDSCAPE_RIGHT)
    main(os.path.dirname(os.path.abspath(__file__)))