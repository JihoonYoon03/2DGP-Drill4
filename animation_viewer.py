from pico2d import *

open_canvas()

character = load_image('Deltarune_Kris.png')
width = character.w
height = character.h

while True:
    for frame in range(0, 8):
        clear_canvas()
        character.clip_draw(7 + frame * 68, height - 336, 62, 49, 400, 300, 124, 98)
        update_canvas()
        delay(0.1)

close_canvas()