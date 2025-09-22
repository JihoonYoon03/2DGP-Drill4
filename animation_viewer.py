from pico2d import *

open_canvas()

character = load_image('Deltarune_Kris.png')
sword_jump_keys = ['dive', 'prepare', 'jump']
animation_names = ['attack', 'item', 'defend', 'sword_jump']
sp_locationY = {'attack' : 336, 'item' : 528, 'defend' : 591, 'sword_jump' : {'dive' : 3889, 'prepare' : 3876, 'jump' : 3880}}
sp_width = {'attack' : 62, 'item' : 62, 'defend' : 34, 'sword_jump' : {'dive' : 37, 'prepare' : 53, 'jump' : 47}}
sp_height = {'attack' : 49, 'item' : 43, 'defend' : 39, 'sword_jump' : {'dive' : 45, 'prepare' : 32, 'jump' : 36}}
sp_posX = {'attack' : 112, 'item' : 56, 'defend' : 0, 'sword_jump' : -80}
sp_posY = {'attack' : -8, 'item' : 16, 'defend' : 0, 'sword_jump' : -28}
animation_frame = {'attack' : 8, 'item' : 8, 'defend' : 6, 'sword_jump' : {'dive' : 3, 'prepare' : 4, 'jump' : 3}}

width = character.w
height = character.h

while True:
    for anim_name in animation_names:
        if anim_name == 'sword_jump':
            for i in range(5):
                spriteX = 94
                sub_animX = 0
                for anim_subname in sword_jump_keys:
                    spriteX += sub_animX
                    for frame in range(animation_frame[anim_name][anim_subname]):
                        clear_canvas()
                        character.clip_draw(spriteX + frame * (sp_width[anim_name][anim_subname] + 6),
                                            height - sp_locationY[anim_name][anim_subname],
                                            sp_width[anim_name][anim_subname],
                                            sp_height[anim_name][anim_subname],
                                            400 + sp_posX[anim_name], 300 + sp_posY[anim_name],
                                            sp_width[anim_name][anim_subname] * 8,
                                            sp_height[anim_name][anim_subname] * 8)
                        update_canvas()
                        delay(0.1)

                    # 다음 스프라이트 세트의 X 좌표 갱신
                    sub_animX = animation_frame[anim_name][anim_subname] * (sp_width[anim_name][anim_subname] + 6)
            delay(1)
        else:
            for i in range(5):
                for frame in range(animation_frame[anim_name]):
                    clear_canvas()
                    character.clip_draw(7 + frame * (sp_width[anim_name] + 6),
                                        height - sp_locationY[anim_name],
                                        sp_width[anim_name],
                                        sp_height[anim_name],
                                        400 + sp_posX[anim_name],
                                        300 + sp_posY[anim_name],
                                        sp_width[anim_name] * 8,
                                        sp_height[anim_name] * 8)
                    update_canvas()
                    delay(0.1)
            delay(1)


close_canvas()