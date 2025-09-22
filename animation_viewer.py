from pico2d import *

open_canvas()

monster = load_image('MapleStory_Taurospear.png')
width = monster.w
height = monster.h


clear_canvas()
monster.clip_draw(0, height - 140, 212, 140, 400, 300)
update_canvas()
delay(2)

close_canvas()