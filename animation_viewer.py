from pico2d import *

open_canvas()

character = load_image('Deltarune_Kris.png')
sword_jump_keys = ['dive', 'prepare', 'jump']
animation_names = ['attack', 'item', 'defend', 'sword_jump']
sprite_locationY = {'attack' : 336, 'item' : 528, 'defend' : 591, 'sword_jump' : {'dive' : 3889, 'prepare' : 3876, 'jump' : 3880}}
sprite_width = {'attack' : 62, 'item' : 62, 'defend' : 34, 'sword_jump' : {'dive' : 37, 'prepare' : 53, 'jump' : 47}}
sprite_height = {'attack' : 49, 'item' : 43, 'defend' : 39, 'sword_jump' : {'dive' : 45, 'prepare' : 32, 'jump' : 36}}
sprite_printX = {'attack' : 28, 'item' : 14, 'defend' : 0, 'sword_jump' : -20}
sprite_printY = {'attack' : -2, 'item' : 4, 'defend' : 0, 'sword_jump' : -8}
animation_frame = {'attack' : 8, 'item' : 8, 'defend' : 6, 'sword_jump' : {'dive' : 3, 'prepare' : 4, 'jump' : 3}}

width = character.w
height = character.h

while True:
    for animation in animation_names:
        if animation == 'sword_jump':
            for i in range(5):
                spriteX = 94
                sub_animX = 0
                for sub_animation in sword_jump_keys:
                    spriteX += sub_animX
                    for frame in range(animation_frame[animation][sub_animation]):
                        clear_canvas()
                        character.clip_draw(spriteX + frame * (sprite_width[animation][sub_animation] + 6),
                                            height - sprite_locationY[animation][sub_animation],
                                            sprite_width[animation][sub_animation],
                                            sprite_height[animation][sub_animation],
                                            400 + sprite_printX[animation], 300 + sprite_printY[animation],
                                            sprite_width[animation][sub_animation] * 2,
                                            sprite_height[animation][sub_animation] * 2)
                        update_canvas()
                        delay(0.1)

                    # 다음 스프라이트 세트의 X 좌표 갱신
                    sub_animX = animation_frame[animation][sub_animation] * (sprite_width[animation][sub_animation] + 6)
            delay(1)
        else:
            for i in range(5):
                for frame in range(animation_frame[animation]):
                    clear_canvas()
                    character.clip_draw(7 + frame * (sprite_width[animation] + 6), height - sprite_locationY[animation],
                                        sprite_width[animation], sprite_height[animation],
                                        400 + sprite_printX[animation], 300 + sprite_printY[animation],
                                        sprite_width[animation] * 2, sprite_height[animation] * 2)
                    update_canvas()
                    delay(0.1)
            delay(1)


close_canvas()