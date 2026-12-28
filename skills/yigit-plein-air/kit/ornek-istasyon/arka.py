"""Gök, karlı dağlar, çamlar."""
from plan import *; FT = ton()
def gok(t):
    y = yy; L = np.interp(y, [0, 220, 420, 600], [.635, .69, .75, .80]).astype(np.float32); tepe, orta, ufuk = hx('#4089dc'), hx('#66a6e6'), hx('#92c2e8')
    C = np.dstack([L]+[np.interp(y, [0, 240, 600], [tepe[i], orta[i], ufuk[i]]).astype(np.float32) for i in (1, 2)]); t.p[:] = rgb(C)
    U = ['#4b9cf0', '#46b0e8', '#83a4f2']; ym = yama(-19, 330, 74, 4); m = np.full((H, W), 255, np.uint8); m[int(680*S):] = 0
    firca(t, m, -19, 300, 58, 3.2, uclu(U, ym, .28, .08), .5, DUZ, 4, .08, 2, False, dL=.009)
    firca(t, m, -19, 210, 30, 1.5, uclu(U, ym, .42, .2), .42, YARI, 5, .08, 3, False, dL=.013)
    firca(t, m, -20, 150, 17, .24, lambda x, y, c, r: [c[0]+r.choice([.030, .036, -.016])*np.interp(y/S, [0, 420], [.45, 1]), c[1]+.003, c[2]*.92], .5, YARI, 6, .1, 4, False)
    # ufka doğru, dağın arkasında açılan hava
    t.buhar(maske('dag'), hx('#bcdcf2'), .45, 40)
def dagboya(t, ad, sir, tepe, uzak=0., tohum=1, esik=(30, 56, 80), orman=1.):
    """fotoğrafın ışığını dört tona keser: orman, gölgeli kaya, açık kaya, kar; üstüne yamaç yönünde küçük kuru fırça"""
    m = maske(ad); ic = m > 127; L = yum(FT[..., 0], .95*S); yk = np.clip((yy-450)/250, 0, 1)
    ym = cog(yama((np.hypot(xx-tepe[0], yy-tepe[1]), np.arctan2(yy-tepe[1], xx-tepe[0])*260), 52, 15, tohum), 3, 1.2)
    G = [['#62768c', '#6d6f94', '#647f8c'], ['#919db8', '#9f96b5', '#93a3b0'], ['#cdcdd9', '#dbcdc3', '#c2cce0'], ['#fff5e0', '#fdeedd', '#f1eef0']]; O = [['#5b7466', '#6c6b72', '#55726f'], ['#87937f', '#948a8c', '#7f9690'], ['#c9c4bb', '#dac8b4', '#bcc4c6'], ['#fbeedb', '#f7e6d2', '#efeae6']]
    kes(t, m, FT, G, ym, esik, G2=O, gecis=np.clip((yk-.36+(gurultu(30, 6)-.5)*.35)/.3, 0, 1)*orman, pus=('#cbdcf0', uzak))
    ac = lambda x, y: np.degrees(np.arctan2(y-tepe[1], x-tepe[0])*.62+np.pi/2*.38)
    firca(t, m, ac, 17, 5, 1.25, lambda x, y, c, r: [c[0]+r.normal(0, .014), c[1]+r.normal(0, .005), c[2]+r.normal(0, .007)], .55, YARI, 14, .12, tohum+5)
    firca(t, m, ac, 12, 2.7, .5, lambda x, y, c, r: [c[0]+r.choice([.055, -.05]), c[1], c[2]], .6, KURU, 13, .1, tohum+6)
    # en parlak kar: birkaç temiz, düz kesik leke; aşağı indikçe seyrelir
    k = ((yum(FT[..., 0], .75*S) > np.percentile(L[ic], 92)) & ic).astype(np.uint8); n, et, st, mr = cv2.connectedComponentsWithStats(k); r = np.random.default_rng(tohum)
    for i in np.argsort(-st[1:, 4])[:420]+1:
        if st[i, 4] < 5*S*S: break
        d = (mr[i][1]/S-450)/250
        if d+r.uniform(-.12, .12) > .46: continue
        x0, y0, w, h = st[i, :4]; c, _ = cv2.findContours((et[y0:y0+h, x0:x0+w] == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        a = cv2.approxPolyDP(max(c, key=len), .8*S, True)[:, 0]+[x0+.5, y0+.5]
        if len(a) > 2: t.cokgen(a, (1-uzak*.6)*hx('#fff6e2')+uzak*.6*hx('#d5e4f2'), .92, m, olcekli=True)
def hac(t):
    c = hx('#fffaf0'); t.cizgi([(617.4, 461), (617.4, 449.5)], 1.7, c, 1, incel=False); t.cizgi([(613.8, 453.4), (621, 453)], 1.5, c, 1, incel=False)
def cammaske():
    b = np.zeros((H, W), np.uint8)
    for p in ([(238,470),(262,530),(262,560),(297,492),(326,518),(342,545),(351,563),(340,600),(345,640),(358,672),(374,708),(372,735),(330,760),(292,772),(290,830),(200,830),(100,744),(120,712),(132,680),(130,612),(165,600),(168,570),(200,530)], [(22,560),(42,590),(58,628),(66,655),(60,690),(84,716),(82,742),(-2,702),(-2,590)]): b = np.maximum(b, pol(*p))
    g = yum(FT[..., 0], .6*S); m = ((g < .50) & (FT[..., 2] > -.035) & (b > 127)).astype(np.uint8)*255; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(2.4*S)),)*2); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
    for (tx, ty, h, w) in ((238,472,120,17),(297.6,495,120,14),(22,565,90,13)): m = np.maximum(m, pol((tx-1.2,ty),(tx+1.2,ty),(tx+w*.55,ty+h*.45),(tx+w,ty+h),(tx-w,ty+h),(tx-w*.55,ty+h*.45)))
    m = np.maximum(m, pol((212,756),(300,748),(342,742),(342,814),(212,828)))
    alt = (yy > np.interp(xx, [0, 120, 150, 200, 240, 290, 340, 372], [660, 735, 700, 660, 640, 650, 700, 716])) & (b > 127); m[alt] = 255; n, et, st, _ = cv2.connectedComponentsWithStats(m); m[(st[:, 4] < 14*S*S)[et]] = 0; return m
def cam(t):
    m = cammaske(); np.save(f'cam-{S:g}.npy', m); ym = yama(35, 46, 26, 9); C = np.zeros((H, W, 3), np.float32)
    for k, h in enumerate(('#38533f', '#345254', '#4b4045')): C[ym == k] = hx(h)
    C[..., 0] += .02*np.clip((yy-520)/200, 0, 1); dok(t, C, m); g = yum(FT[..., 0], 1.1*S); q = np.percentile(g[m > 127], [45, 74, 91]); eks = lambda x: np.array([22, 238, 299])[np.argmin(np.abs(np.array([22, 238, 299])-x-(6 if 262 < x < 280 else 0)))]
    kn = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=int(2*S))
    def renk(x, y, c, r):
        l = g[y, x]; sol = x/S < eks(x/S)+4; u = r.random(); e = eks(x/S)
        if y/S < {22: 600, 238: 512, 299: 530}[int(e)]: return hx(r.choice(['#4c6a45', '#3f5f4c', '#38523f']))
        if (l > q[2] and u < .75) or (sol and u < .05): return hx(r.choice(['#a3a65c', '#969d55', '#b8ab70']))
        if l > q[1] or (sol and u < .22): return hx(r.choice(['#6b8549', '#77874b', '#5e8156']))
        if l > q[0]: return hx(r.choice(['#4c6a45', '#436853', '#576440']))
        return hx(r.choice(['#314b40', '#2f4951', '#4c3d45', '#384f3a']))
    def ac(x, y): e = eks(x); d = np.clip(abs(x-e)/60, 0, 1); a = 58-34*d; return a if x > e else 180-a
    firca(t, m, ac, 17, 5.4, 2.6, renk, .95, TARAK, 13, .22, 21, False, sira='y'); firca(t, m, ac, 12, 3.6, 1.9, renk, .95, TUTAM, 16, .25, 22, False)
    for (a, b) in (((238, 474), (237, 640)), ((297.6, 496), (299, 650)), ((22, 567), (21, 660))): t.cizgi([a, b], 2.2, hx('#4a4340'), .75, m)
if __name__ == '__main__':
    import time; z = time.time(); t = Tuval('#8fc0ee'); gok(t); print('gök', round(time.time()-z, 1)); dagboya(t, 'sag_dag', SIRT_SAG, (965, 440), .24, 3, (26, 54, 82), .12); dagboya(t, 'sol_dag', SIRT_SOL, (-40, 470), .18, 7, (34, 62, 86), .3); dagboya(t, 'dag', SIRT, (598, 420), .02, 1, (34, 60, 84)); hac(t); print('dağ', round(time.time()-z, 1)); cam(t); print('çam', round(time.time()-z, 1), t.n); sakla(t, 'arka'); gor(t, 'b1.jpg', (0, 0, 1086, 800), 1200)
