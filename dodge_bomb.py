import os
import random
import sys
import pygame as pg



WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP:(0,-5),
    pg.K_DOWN:(0,+5),
    pg.K_LEFT:(-5,0),
    pg.K_RIGHT:(+5,0)
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(rct:pg.Rect)->tuple[bool, bool]:
    """
    引数：こうかとんRectが爆弾Rect
    戻り値：タプル（横方向判定結果、縦方向判定結果）
    仮面内ならTrue,画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH <rct.right:  # 横方向のはみ出しチェック
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向のはみ出しチェック
        tate = False
    return yoko, tate

def gemeover(screen: pg.Surface) -> None:
    """
    引数：ゲームのメイン画面Surface
    戻り値：None
    メイン画面上にゲームオーバーのオーバーレイを表示する。
    画面を半透明の黒で覆い、「Game Over」テキストと
    指定された画像（fig/8.png）を中央に表示する。
    """
    kr_surf = pg.Surface((WIDTH,HEIGHT)) 
    kr_surf.set_alpha(200)  # 透明度
    kr_surf.fill((0, 0, 0)) # 背景を黒で塗りつぶす (半透明の黒画面になる)

    font = pg.font.Font(None, 80)  # Noneはデフォルトフォント
    text_surf = font.render("Game Over", True, (255, 255, 255)) # 白文字
    kr_surf.blit(text_surf, [400,300])

    kk2_img = pg.image.load("fig/8.png")
    kk3_img = pg.image.load("fig/8.png")
    kk2_rct = kk2_img.get_rect()
    kk3_rct = kk3_img.get_rect()
    kk2_rct.center = 750, 310  # 描画する座標
    kk3_rct.center = 350, 310  # 描画する座標
    kr_surf.blit(kk2_img, kk2_rct)
    kr_surf.blit(kk3_img, kk3_rct)
    screen.blit(kr_surf, (0, 0))  # 画面全体にkr_surfを描画

def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
        bb_imgs.append(bb_img)


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20,20))  # 空のSurface

    pg.draw.circle(bb_img , (255, 0, 0),(10, 10), 10)
    bb_img.set_colorkey((0, 0, 0))
    bb_rct = bb_img.get_rect()
    bb_rct.center = random.randint(0, WIDTH) , random.randint(0, HEIGHT)
    vx, vy = +5, +5 
    
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        if kk_rct.colliderect(bb_rct):  # こうかとんと爆弾が衝突したら
            print("ゲームオーバー")
            gemeover(screen) # gemeover関数を呼び出し、画面に描画
            pg.display.update() # 描画を更新してユーザーに見せる
            pg.time.wait(5000)
            return

        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for k, mv in DELTA.items():
            if key_lst[k]:
                sum_mv[0] += mv[0]  # 横方向の移動量
                sum_mv[1] += mv[1]  # 縦方向の移動量
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True,True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])  # 移動をなっ片言にする
        screen.blit(kk_img, kk_rct)
        yoko,tate = check_bound(bb_rct)
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1
        if not tate:  # 縦方向にはみ出ていたら
            vy *= -1      
        bb_rct.move_ip(vx, vy)
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)

if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
