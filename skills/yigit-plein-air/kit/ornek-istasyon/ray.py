"""Alçak peron, çakıl, raylar, traversler, çit, öndeki ray, teller, sol üst köşedeki saçak."""
from plan import *; k, el = leke, elips; FT = ton()
def bant(ust, alt, x0=-2, x1=1088): return ser(ust, alt, x0, x1, 40)
def traversler(t, L, w, h, m=None, iz=1):
    r = np.random.default_rng(9)
    for cx, cy in L:
        a, b = w(cx)*r.uniform(.94, 1.06), h(cx)*r.uniform(.94, 1.06); p = [(cx-.5*a,cy+.30*b),(cx-.08*a,cy-.5*b),(cx+.40*a,cy-.44*b),(cx+.5*a,cy-.12*b),(cx+.14*a,cy+.5*b),(cx-.36*a,cy+.42*b)]
        t.cokgen(np.array(p)+[1.5, 2.4], hx('#6f5a5c'), .8, m); t.cokgen(p, hx('#f0e2cc'), 1, m, sol=(20, None, None), renk2=hx('#cbb8b0')); t.cokgen([(cx+.10*a,cy-.47*b),(cx+.40*a,cy-.44*b),(cx+.5*a,cy-.12*b),(cx+.30*a,cy+.12*b)], hx('#b7a3a4'), .8, m); t.cokgen([(cx-.42*a,cy+.24*b),(cx-.08*a,cy-.42*b),(cx+.02*a,cy-.42*b),(cx-.28*a,cy+.30*b)], hx('#fff6e4'), .7, m)
        # kenarına yığılan taşlar traversin köşelerini kırar
        for u, v in ((-.47,.36), (-.30,.46), (-.12,.50), (.06,.52), (.22,.40), (.38,.18), (.50,-.02), (-.36,.12), (.44,-.34)):
            if r.random() < .22: continue
            q = b*r.uniform(.13, .24); x_, y_ = cx+u*a+r.uniform(-2, 2), cy+v*b+r.uniform(-1.5, 1.5); n = np.linspace(0, 2*np.pi, 6, endpoint=False)+r.uniform(-.3, .3, 6); z = q*r.uniform(.75, 1.15, 6); pt = np.c_[x_+np.cos(n)*z*1.25, y_+np.sin(n)*z]; c = hx(r.choice(['#cda88a', '#b3918b', '#a29491', '#b99c84'])); t.cokgen(pt+[.8, 1.1], c-[.12, 0, 0], .85, m); t.cokgen(pt, c+[r.uniform(-.03, .05), 0, 0], .96, m)
def ray(t, f, kal, ust, kafa):
    """bir ray: parlak üst, koyu ince gölge, pas rengi gövde, alttaki gölge"""
    x = np.linspace(-2, 1088, 60); g = lambda o: (lambda a: f(a)+kal(a)*o)
    k(t, bant(f, g(1.02)), '#8b5b4b', r2='#7a4d49'); m = pol(*bant(g(.42), g(.82))); firca(t, m, 6.5, 40, 5, 1.5, uclu(['#a86f52', '#8a5a5e', '#94694a'], yama(6, 60, 8, 51), .85), .8, DUZ, 1.5, 0, 52, dL=.02)
    k(t, bant(g(.16), g(.44)), '#4b3843'); k(t, bant(g(.84), g(1.12)), '#43333d'); k(t, bant(f, g(.18)), '#6e7fae'); t.cizgi([(a, f(a)+kal(a)*.05) for a in x], ust, hx(kafa), 1, incel=False)
def alt(t):
    # alçak peron: beton, sarı çizgi, kenar, altındaki gölge, dökülmüş beton
    k(t, bant(CIT, AP), '#ead9c2', r2='#d9c6b4'); m = pol(*bant(CIT, AP)); firca(t, m, 4.5, 60, 7, 1.4, uclu(['#efdcb4', '#e2cdc6', '#dcd8c8'], yama(4, 90, 9, 53), .85), .75, DUZ, 1.5, 0, 54, dL=.014)
    x = np.linspace(-2, 1088, 60); k(t, bant(lambda a: SARI(a)-np.interp(a, [0, 1086], [2, 3.4]), lambda a: SARI(a)+np.interp(a, [0, 1086], [2, 3.4])), '#ffcf6b'); firca(t, pol(*bant(lambda a: SARI(a)-3, lambda a: SARI(a)+3)), 4.6, 26, 3, .5, lambda x, y, c, r: hx(r.choice(['#ffdc8c', '#f2b750', '#ead2a0'])), .7, KURU, 1, 0, 55)
    ki = lambda a: AP(a)-np.interp(a, [0, 1086], [8, 13]); t.cizgi([(a, ki(a)) for a in x], 1.5, hx('#9c8784'), .8, incel=False); r = np.random.default_rng(8)
    for a in np.arange(3, 1086, 16.): a += r.uniform(-9, 9); cz(t, (a, ki(a)+1), (a+r.uniform(-.5, .5), ki(a)+(AP(a)-ki(a))*r.uniform(.4, .95)), r.uniform(1, 3), r.choice(['#b7a29c', '#cdb7a6', '#a8959c']), r.uniform(.35, .8))
    k(t, bant(AP, APG), '#4c4150', r2='#6a5c68'); firca(t, pol(*bant(AP, APG)), 5.5, 44, 7, 1.2, uclu(['#4d4a63', '#5b434e', '#4c4d50'], yama(5, 60, 8, 56), .8), .75, DUZ, 1.5, 0, 57, dL=.014)
    cb = lambda a: APG(a)+np.interp(a, [0, 1086], [6, 16]); k(t, bant(APG, lambda a: R1(a)+2), '#b99f8b'); k(t, bant(lambda a: APG(a)-1, cb), '#d8c9b8'); m = pol(*bant(lambda a: APG(a)+np.interp(a, [0, 1086], [3, 9]), lambda a: R1(a)+1)); tas(t, m, lambda y: np.interp(y, [1130, 1270], [2.2, 4.6]), ['#cfae90', '#b99a94', '#a89a92', '#dcc4a6'], 4200, 61)
    # raylar arası ve rayın önü: güneşli çakıl, traversler
    k(t, bant(lambda a: R1(a)+R1K(a)*.9, R2), '#a88c7c'); m = pol(*bant(lambda a: R1(a)+R1K(a)*.95, lambda a: R2(a)+2)); tas(t, m, lambda y: np.interp(y, [1160, 1330], [2.4, 5]), ['#c9a588', '#b08e8a', '#9d9090', '#d8bb9b'], 3600, 62, ton=FT, pay=.2)
    w = lambda x: np.interp(x, [0, 300, 600, 1086], [38, 46, 50, 48]); traversler(t, [(42,1165),(74,1171),(108,1177),(146,1182),(183,1187),(225,1191),(260,1197),(300,1203),(342,1209),(387,1215),(437,1223),(487,1230),(542,1239),(601,1247),(659,1254),(730,1264),(799,1273),(874,1285),(955,1296),(1040,1309)], w, lambda x: np.interp(x, [0, 500, 1086], [9, 18, 23]), m)
    k(t, bant(lambda a: R2(a)+R2K(a)*.9, lambda a: CG(a)+4), '#ab8f7e'); m = pol(*bant(lambda a: R2(a)+R2K(a)*.95, lambda a: CG(a)+5)); tas(t, m, lambda y: np.interp(y, [1190, 1440], [2.8, 6.6]), ['#d0ab8b', '#b8938c', '#a39592', '#dcc09f', '#a88670'], 6800, 63, ton=FT)
    traversler(t, [(37,1209),(83,1214),(129,1219),(171,1229),(217,1236),(260,1244),(317,1253),(371,1262),(429,1270),(492,1282),(550,1291),(630,1304),(709,1317),(792,1331),(888,1348),(982,1364),(1080,1381)], w, lambda x: np.interp(x, [0, 500, 1086], [14, 20, 26]), m)
    ray(t, R1, R1K, 2.6, '#e8effc'); ray(t, R2, R2K, 2.4, '#c4d0ee')
    m = pol(*bant(CIT, APG)); boya(t, m, 34, 6.5, 1.3, 5, 91, .018, .008); m = np.maximum(pol(*bant(lambda a: R1(a)+3, lambda a: R1(a)+R1K(a)*1.1)), pol(*bant(lambda a: R2(a)+3, lambda a: R2(a)+R2K(a)*1.1))); boya(t, m, 30, 5, 1.2, 6.5, 92, .022, .009)
def on(t):
    """gölgedeki çakıl ve en öndeki ray: resmin tek koyu kütlesi, sade"""
    m = pol(*bant(CG, lambda a: 1452)); k(t, bant(CG, lambda a: 1452), '#54475a', r2='#43394a'); t.buhar(pol(*bant(lambda a: CG(a)-1, lambda a: CG(a)+9)), hx('#6b5866'), .6, 3, 255-m)
    tas(t, m, lambda y: np.interp(y, [1250, 1448], [4.4, 9.4]), ['#5d5270', '#6a5058', '#535c6c', '#5a4a52'], 3000, 64, (-.05, .05), .09, .05); tas(t, m, lambda y: np.interp(y, [1250, 1448], [4, 8]), ['#87707a', '#786c88', '#94807a'], 60, 65, (-.05, .03), .12, .06)
    t.cizgi([(a, CG(a)+7) for a in np.linspace(-2, 1088, 60)], 3, hx('#3b3142'), .8, incel=False)
    f, z = YR, lambda a: np.interp(a, [0, 200, 420], [9, 10, 11]); x = np.linspace(-2, 420, 30); gd = lambda a: np.interp(a, [0, 83, 167, 260, 420], [1386, 1411, 1436, 1462, 1500]); k(t, [(-2,1384),(83,1409),(167,1434),(215,1452),(-2,1452)], '#4a3f50'); tas(t, pol((-2,1386),(83,1411),(167,1436),(215,1452),(-2,1452)), lambda y: 8., ['#5a4f68', '#64505a', '#4f5766'], 200, 66, (-.05, .05), .09, .05)
    k(t, [(-2,1417),(34,1404),(62,1407),(30,1424),(-2,1436)], '#8d8297'); k(t, [(-2,1417),(34,1404),(44,1405),(4,1421)], '#aaa0b2', .9); k(t, [(56,1452),(100,1425),(128,1433),(104,1452)], '#8d8297'); k(t, [(56,1452),(100,1425),(110,1428),(72,1452)], '#aaa0b2', .9)
    k(t, np.r_[np.c_[x, [f(a) for a in x]], np.c_[x, [gd(a) for a in x]][::-1]], '#453845', r2='#574351'); firca(t, pol(*np.r_[np.c_[x, [f(a)+z(a)+4 for a in x]], np.c_[x, [gd(a)-3 for a in x]][::-1]]), 15, 60, 9, 1.1, uclu(['#5a4046', '#474660', '#55483f'], yama(15, 90, 12, 67), .85), .75, DUZ, 1.5, 0, 68, dL=.012)
    k(t, np.r_[np.c_[x, [f(a) for a in x]], np.c_[x, [f(a)+z(a) for a in x]][::-1]], '#8fb1f2', r2='#7a98e4'); t.cizgi([(a, f(a)+1.4) for a in x], 2.4, hx('#e4eeff'), .95, incel=False); t.cizgi([(a, f(a)+z(a)-.6) for a in x], 1.8, hx('#4a5a96'), .9, incel=False)
def cit(t):
    r = np.random.default_rng(4); alt_ = lambda x: np.interp(x, [0, 1086], [1252, 1452])
    # tel örgü: iki yönde ince, yer yer silinen çizgiler
    pn = [(-2, 55), (67, 284), (301, 600), (625, 1064)]; G = np.zeros((H, W), np.uint8)
    for a, b in pn: G = np.maximum(G, pol(*ser(lambda x: CIT(x)+3, lambda x: CG(x)-2, a, b)))
    sil = gurultu(46, 12); M = np.zeros((H, W), np.uint8); kc = lambda x: np.interp(x, [0, 1086], [7.4, 12.6])
    for y_, yon in ((-1, 1), (1, -1)):
        x = -420.
        while x < 1520:
            a = np.array([x, 1060.]); b = np.array([x+yon*400*np.interp(np.clip(x, 0, 1086), [0, 1086], [.62, .92]), 1460.]); cv2.line(M, tuple(np.round(a*S*16).astype(int).tolist()), tuple(np.round(b*S*16).astype(int).tolist()), 255, max(1, round(.62*S)), cv2.LINE_AA, 4); x += kc(np.clip(x+yon*110, 0, 1086))
    al = (np.minimum(M, G).astype(np.float32)/255*(.18+.30*np.clip((sil-.32)*2.6, 0, 1)))[..., None]; t.p += (rgb(hx('#4b3e4c'))-t.p)*al
    for a, b in CITDIK: cz(t, a, b, np.interp(a[0], [0, 1086], [2.4, 3.8]), '#4a3e4c'); cz(t, (a[0]-.9, a[1]+3), (b[0]-.9, b[1]-6), .8, '#8f7c86', .7)
    x = np.linspace(-2, 1086, 60); t.cizgi([(a, CIT(a)+.8) for a in x], 3.4, hx('#443744'), 1, incel=False)
    for (a, b), (c, d), w in DIREK: k(t, [(a-w/2,b-1),(a+w/2,b-1),(c+w/2,d),(c-w/2,d)], '#52445a', r2='#463a48'); cz(t, (a-w*.26, b+3), (c-w*.26, d-6), w*.22, '#a08c98', .85); k(t, [(a-w*.8,b-4),(a+w*.8,b-4),(a+w*.8,b),(a-w*.8,b)], '#3f3342')
def teller(t):
    r = '#38426c'
    for a, b, g in TELLER: cz(t, a, b, g*.6, r, .95)
    cm = np.load(f'cam-{S:g}.npy'); acik_ = cv2.subtract(np.full((H, W), 255, np.uint8), cm)
    for a, b, g in (((0,639),(330,581.4),1.2), ((0,671),(330,593),1.6), ((71,705),(330,657.6),1.), ((130,720),(360,682.4),.9)): cz(t, a, b, g, r, .85, acik_); cz(t, a, b, g, r, .42, cm)
    for a, b, g, al in (((330,658),(700,585),1.25,.75), ((700,585),(1086,506),1.25,.75), ((330,683),(1086,557),1.1,.6), ((326,751),(700,703),1.4,.0), ((872,690),(1086,652),1.4,.0)): cz(t, a, b, g, r, al)
    cz(t, (122.4, 91), (92.2, 278), 1.4, r, .9); k(t, [(89.6,272),(94,271),(95.4,276),(91.6,282),(88.4,278)], r); cz(t, (510.6, 0), (510.6, 0), .1, r, 0); cz(t, (510.4, 426), (511, 538), 1.5, r, .92); k(t, [(508.4,535),(513.4,534.6),(514.6,543),(511,548),(507.4,543)], r); k(t, [(509.2,536.6),(511,536.2),(510.6,542.6),(509,542.6)], '#8a96c4', .9); k(t, [(119.4,89.6),(125.6,87),(126.6,91.4),(120.6,94)], r); k(t, [(507.6,424),(513.4,423),(513.6,429),(507.8,430)], r)
def kose(t):
    k(t, [(-2,-2),(94,-2),(82,7),(77,5.4),(73,8.6),(70,15.6),(58,23),(52.4,20.6),(48,24),(45.6,31.4),(34,39),(28.6,37),(25,41),(23,46.6),(10,55.6),(5.6,53.4),(2,57),(-2,63)], '#5a3a48', r2='#6e4650', aci=30); firca(t, pol((-2,-2),(90,-2),(68,14),(44,30),(20,46),(-2,58)), -33, 40, 8, .9, uclu(['#74464c', '#4f4060', '#5e4a44'], yama(-33, 40, 12, 71), .9), .75, DUZ, 3, 0, 72, dL=.014)
    for a, b in (((-2,42),(66,-2)),((-2,20),(34,-2))): cz(t, a, b, 1.8, '#3e2c3c', .7)
    t.cizgi([(0,60),(5.6,52.4),(10,54.6),(23,45.6),(28.6,36),(34,38),(45.6,30.4),(52.4,19.6),(58,22),(70,14.6),(76.6,4.6),(82,6),(92,-1)], 1.3, hx('#b9788a'), .8, incel=False)
if __name__ == '__main__':
    import time; z = time.time(); t = yukle('peron'); lam = t.p.copy(); alt(t); on(t)
    # lamba direğinin dibi alçak peronun önünde kalır
    m = pol((240,1050),(256,1050),(254.6,1090),(241,1090)).astype(np.float32)[..., None]/255; t.p += (lam-t.p)*m; cit(t)
    el_titret(t, pol(*bant(lambda a: DUDAK2(a)+2, lambda a: 1460)), .55, 15, 8); teller(t); kose(t); print('ray', round(time.time()-z, 1), t.n); bitir(t, 'resim.png'); gor(t, 'tam.jpg')
