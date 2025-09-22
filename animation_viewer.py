from pico2d import *

open_canvas()

character = load_image('Deltarune_Kris.png')
animation_names = ['attack', 'item', 'defend', {'sword_jump' : ['dive', 'prepare', 'jump']}]
spriteY = {'attack' : 336, 'item' : 528, 'defend' : 590, 'sword_jump' : {'dive' : 3889, 'prepare' : 3876, 'jump' : 3880}}
spriteW = {'attack' : 62, 'item' : 62, 'defend' : 34, 'sword_jump' : {'dive' : 37, 'prepare' : 53, 'jump' : 47}}
spriteH = {'attack' : 49, 'item' : 43, 'defend' : 39, 'sword_jump' : {'dive' : 45, 'prepare' : 32, 'jump' : 36}}
animation_frame = {'attack' : 8, 'item' : 8, 'defend' : 6, 'sword_jump' : {'dive' : 3, 'prepare' : 4, 'jump' : 3}}

width = character.w
height = character.h

while True:
    for animation in animation_names:
        if type(animation) == dict:
            break
        for frame in range(animation_frame[animation]):
            clear_canvas()
            character.clip_draw(7 + frame * (spriteW[animation] + 6), height - spriteY[animation],
                                spriteW[animation], spriteH[animation], 400, 300, spriteW[animation] * 2, spriteH[animation] * 2)
            update_canvas()
            delay(0.1)

close_canvas()