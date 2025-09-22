from pico2d import *

open_canvas()

monster = load_image('MapleStory_Taurospear.png')
width = monster.w
height = monster.h

while True:
    for frame in range(0, 8):
        clear_canvas()
        monster.clip_draw(frame * 206, height - 140, 206, 140, 400, 300)
        update_canvas()
        delay(0.1)

close_canvas()