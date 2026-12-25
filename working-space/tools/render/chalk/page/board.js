// One page for every lesson. window.DATA = { board, words } is injected by render.mjs; the picture is a
// pure function of time: window.render(t).
import { Stroke, COLORS, bake, drawStroke } from '/lemo/chalk.js';
import { loadSvgFont, writeLatin, latinWidth } from '/lemo/latin.js';
import { installDeposit, grainTile } from '/lemo/grain.js';
import { FIGURES } from '/page/figures.js';

const W = innerWidth, H = innerHeight, format = H > W ? 'vertical' : 'landscape';
const { board, words } = window.DATA;
const ACCENT = 'yellow', ERASE = .35, LEAD = .4, TAIL = .8;
// Board colours. `green` was picked by Narron; window.DATA.theme picks another one.
const THEMES = {
  dark:  { slate: '#0f1c15', shade: .035, wood: '#6b4a2b', edge: '#3d2915' },
  green: { slate: '#2e6b4f', shade: .018, wood: '#c8955a', edge: '#8c5f31' },
  teal:  { slate: '#1f6f78', shade: .018, wood: '#d9a866', edge: '#96693a' },
  blue:  { slate: '#35609a', shade: .018, wood: '#d9a866', edge: '#96693a' },
};
const theme = THEMES[window.DATA.theme || 'green'];
if (!theme) throw new Error('unknown theme ' + window.DATA.theme);

// Slots [x, y, w, h]. Both formats use the same ops; only these rectangles differ.
const LAYOUT = {
  vertical: {
    // NS-05
    ns05_h:[40,150,1000,210], ns05_mid:[240,440,600,600], ns05_key:[40,450,1000,320], ns05_foot:[40,1090,1000,200], ns05_a:[40,390,1000,200], ns05_b:[40,660,1000,220], ns05_c:[40,960,1000,270], ns05_h1:[40,80,1000,130], ns05_h2:[40,230,1000,130], ns05_many:[190,390,700,700], ns05_l3l:[80,400,420,420], ns05_l3r:[580,400,420,420], ns05_same:[40,830,1000,210], ns05_noscript:[40,1085,760,130], ns05_nopaper:[820,1065,170,170], ns05_word:[30,150,1020,260], ns05_mean:[40,450,1000,270], ns05_gl:[60,760,460,460], ns05_gr:[560,760,460,460], ns05_gc:[440,870,200,200], ns05_down:[440,1100,200,200], ns05_clock:[290,420,500,500], ns05_many_words:[40,930,1000,160], ns05_minute:[40,1110,1000,180], ns05_beats:[190,275,700,700], ns05_updown_t:[40,660,1000,170], ns05_voice:[240,640,600,600], ns05_sure:[40,1100,800,190], ns05_sureq:[830,1090,200,200], ns05_small:[40,420,1000,180], ns05_first:[40,640,1000,180], ns05_sit:[240,880,600,280], ns05_sitmark:[405,1165,140,140], ns05_nc:[40,390,1000,180], ns05_bigq:[320,580,440,440], ns05_helps:[40,1070,440,180], ns05_fails:[600,1070,440,180], ns05_face:[400,320,260,260], ns05_w1:[40,590,1000,105], ns05_w2:[40,735,1000,105], ns05_w3:[40,880,1000,105], ns05_view:[40,1040,1000,105], ns05_score:[40,1180,1000,100], ns05_p3:[40,90,1000,110], ns05_ch:[40,200,1000,200], ns05_ak:[40,450,1000,240], ns05_cp:[60,420,270,270], ns05_ra:[390,440,650,130], ns05_bh:[390,590,650,130], ns05_ft:[40,785,1000,120], ns05_fr:[400,895,270,270], ns05_fb:[40,1165,1000,100], ns05_ul:[90,-65,900,900], ns05_sen:[40,390,1000,360], ns05_pl:[60,780,440,440], ns05_pr:[580,780,440,440], ns05_pc:[440,900,200,200], ns05_some:[40,130,1000,240], ns05_friends:[340,410,400,400], ns05_never:[40,850,1000,220], ns05_turn:[40,110,1000,150], ns05_notsh:[40,295,1000,110], ns05_sent:[40,450,1000,440], ns05_cup:[390,940,300,300], ns05_aloud:[40,970,1000,190], ns05_morning_a:[40,390,1000,150], ns05_sun:[340,570,400,400], ns05_morning:[40,1010,1000,250], ns05_kl:[60,480,460,460], ns05_kr:[560,480,460,460], ns05_kinds:[40,1000,1000,240], ns05_asha:[30,470,370,370], ns05_card:[380,510,320,320], ns05_idris:[680,470,370,370], ns05_asha_n:[30,860,370,160], ns05_idris_n:[680,860,370,160], ns05_read:[40,1060,1000,200], ns05_hears:[40,120,1000,230], ns05_phone:[340,380,400,400], ns05_ask:[40,800,1000,260], ns05_which:[40,1090,1000,200], ns05_next:[420,1060,240,240], ns05_flu_t:[40,95,1000,100], ns05_flu:[40,220,1000,220], ns05_study:[240,440,600,600], ns05_jc:[40,1110,1000,180],
    a108_l1: [60, 240, 460, 240], a108_l2: [60, 500, 460, 180], a108_l3: [560, 240, 460, 240], a108_l4: [560, 500, 460, 180],
    a108_s1: [60, 760, 960, 180], a108_s2: [60, 990, 960, 180], a108_op: [60, 760, 960, 180],
    a109_long: [60, 700, 960, 320], a109_top1: [60, 170, 960, 420], a109_mid: [60, 640, 960, 140],
    a108_ar: [390, 930, 300, 200], a108_bn: [60, 1120, 960, 160], a108_fig: [340, 950, 400, 340], a108_ok: [60, 1040, 960, 220], a108_h: [60, 190, 960, 220],
    a108_p1: [120, 430, 380, 160], a108_q1: [580, 430, 380, 160],
    a108_p2: [120, 610, 380, 160], a108_q2: [580, 610, 380, 160],
    a108_p3: [120, 790, 380, 160], a108_q3: [580, 790, 380, 160],
    a108_p4: [120, 970, 380, 160], a108_q4: [580, 970, 380, 160],
    a108_w1: [60, 360, 960, 180],
    a108_w2: [60, 570, 960, 180],
    a108_w3: [60, 780, 960, 180],
    a107_h: [60, 260, 960, 130], a107_d1: [690, 450, 340, 340], a107_d2: [690, 860, 340, 340],
    a107_c1: [50, 460, 620, 320], a107_c2: [50, 870, 620, 320],
    a109_o1: [60, 230, 960, 150], a109_o2: [60, 510, 960, 150], a109_o3: [60, 800, 960, 150], a109_o4: [60, 1090, 960, 150],
    a107_v1: [60, 320, 960, 200], a107_w1: [60, 520, 960, 170], a107_v2: [60, 780, 960, 200], a107_w2: [60, 980, 960, 170], a107_opt: [60, 760, 960, 180], a107_y1: [60, 420, 960, 190], a107_y2: [60, 660, 960, 190], a107_y3: [60, 900, 960, 190],
    a109_r4s: [60, 1030, 960, 190],
    a109_c1: [60, 440, 440, 150], a109_c2: [580, 440, 440, 150], a109_c3: [60, 700, 440, 150], a109_c4: [580, 700, 440, 150], a109_c5: [60, 960, 440, 150], a109_c6: [580, 960, 440, 150],
    a109_r1: [60, 200, 960, 200], a109_r2: [60, 480, 960, 210], a109_r3: [60, 770, 960, 210], a109_r4: [60, 1060, 960, 210],
    a107_s: [60, 480, 960, 220], a107_s2: [60, 760, 960, 260], a107_bot: [60, 1040, 960, 230], a107_bot2: [60, 1150, 960, 150], a107_ul: [60, 760, 460, 180], a107_ur: [560, 760, 460, 180], a107_ur2: [60, 960, 960, 170], a107_f: [280, 760, 520, 520], a107_ph: [720, 430, 260, 260],
    a106_o: [60, 720, 960, 280],
    a106_qs: [60, 420, 960, 280],
    a106_t1: [60, 290, 580, 180], a106_t2: [60, 660, 580, 180], a106_t3: [60, 1030, 580, 180], a106_g1: [660, 230, 340, 300], a106_g2: [660, 600, 340, 300], a106_g3: [660, 970, 340, 300], a106_top: [390, 460, 300, 300],
    ns01_fig: [315, 880, 450, 370], ns01_say: [60, 460, 960, 420], ns04_say: [60, 460, 960, 420], ns03_t: [60, 250, 960, 150], ns03_p1: [60, 480, 960, 130], ns03_p2: [60, 680, 960, 130], ns03_p3: [60, 880, 960, 130], ns03_c5: [60, 980, 960, 180], ns03_s: [60, 440, 960, 320], ns03_wide: [490, 950, 100, 100], ns01_a1: [60, 400, 960, 130], ns01_b1: [60, 548, 960, 105], ns01_a2: [60, 690, 960, 130], ns01_b2: [60, 838, 960, 105], ns01_a3: [60, 980, 960, 130], ns01_b3: [60, 1128, 960, 105], ns01_rule1: [520, 660, 40, 40], ns01_rule2: [520, 950, 40, 40], ns01_w: [60, 440, 960, 180], ns01_fl: [60, 650, 460, 650], ns01_fr: [560, 650, 460, 650], ns01_u: [60, 250, 960, 200], ns01_ud: [60, 470, 960, 130], ns01_s: [60, 760, 960, 200], ns01_sd: [60, 980, 960, 260], ns01_r1: [90, 430, 900, 250], ns01_neq: [400, 670, 280, 280], ns01_r2: [90, 1000, 900, 280], ns01_c1: [60, 300, 960, 180], ns01_c2: [60, 520, 960, 180], ns01_c3: [60, 755, 960, 150], ns01_c4: [60, 960, 960, 180], ns03_beats: [140, 540, 800, 800], ns04_mid: [240, 700, 600, 600],
    // two columns: a label with a figure under it
    a106_l: [60, 520, 460, 220], a106_r: [560, 520, 460, 220], a106_fl: [80, 780, 430, 430], a106_fr: [570, 780, 430, 430], a106_q: [260, 1000, 560, 320],
    ns02_l: [60, 520, 460, 220], ns02_r: [560, 520, 460, 220], ns02_fl: [80, 780, 430, 430], ns02_fr: [570, 780, 430, 430],
    ns02_key: [60, 180, 960, 240],
    ns02_h: [60, 180, 960, 240], ns02_h1: [60, 200, 960, 150], ns02_mid: [240, 450, 600, 600], ns02_foot: [60, 1040, 960, 200], ns02_big: [140, 380, 800, 800],
    ns02_beats: [140, 420, 800, 800], ns02_top: [90, 420, 900, 115], ns02_bot: [90, 1125, 900, 110], ns02_sent: [60, 440, 960, 420], ns02_under: [240, 760, 600, 600],
    key: [90, 190, 900, 230], text: [60, 460, 960, 420], fig: [280, 870, 520, 430], sub: [80, 1320, 920, 130],
    hook1: [90, 300, 900, 260], hook2: [90, 640, 900, 260], hook3: [90, 980, 900, 260],
    key1: [80, 230, 380, 300], fig1: [500, 230, 500, 300], key2: [80, 600, 380, 300], fig2: [500, 600, 500, 300],
    key3: [80, 970, 380, 300], fig3: [500, 970, 500, 300],
    title: [90, 210, 900, 180],
    school: [290, 850, 500, 320], workpin: [90, 1180, 120, 120], work: [230, 1180, 760, 120],
    look1: [90, 240, 430, 380], look2: [560, 240, 430, 380], paper: [365, 740, 350, 320],
    ask: [90, 220, 900, 260], pick1: [90, 520, 300, 190], pick2: [390, 520, 300, 190], pick3: [690, 520, 300, 190],
    next: [90, 1120, 900, 90], nextarrow: [450, 1205, 180, 165], q1: [60, 420, 960, 280], q2: [60, 720, 960, 280], q3: [60, 1020, 960, 280],
    // larger areas: a sentence on top with a big figure or big words under it
    head: [90, 190, 900, 230], ask1: [90, 300, 900, 300], ask2: [90, 690, 900, 300], top: [60, 170, 960, 420], low: [190, 620, 700, 660], pair1: [90, 420, 900, 300], pair2: [90, 800, 900, 300],
    row2: [60, 630, 960, 180], row3: [60, 820, 960, 180], strip: [140, 740, 800, 800], strip_side: [140, 740, 800, 800], strip_mid: [140, 740, 800, 800],
    figtop: [315, 610, 450, 420], list: [60, 900, 960, 390], mid: [60, 640, 960, 200], midfig: [290, 860, 500, 440], under: [60, 940, 960, 300],
    big2: [60, 640, 960, 260], big3: [60, 960, 960, 300], b1: [60, 680, 440, 260], b2: [580, 680, 440, 260], b3: [60, 1000, 960, 260],
    two1: [130, 900, 380, 390], two2: [570, 900, 380, 390], sum1: [60, 480, 640, 220], sum1s: [720, 480, 280, 220],
    who1: [90, 470, 430, 500], who2: [560, 470, 430, 500],
    tri1: [60, 600, 310, 320], tri2: [385, 600, 310, 320], tri3: [710, 600, 310, 320], land: [140, 560, 800, 700], town: [330, 700, 420, 420],
    // A1-12
    a112_r1: [60, 200, 960, 200], a112_r2: [60, 470, 960, 220], a112_r3: [60, 770, 960, 220], a112_r4: [60, 1040, 960, 220],
    a112_than: [340, 260, 400, 200], a112_oval: [240, 60, 600, 600], a112_fork: [390, 480, 300, 300],
    a112_duo: [240, 580, 600, 600], a112_left: [290, 1170, 220, 110], a112_right: [600, 1170, 220, 110],
    a112_duo2: [290, 700, 500, 500], a112_left2: [310, 1190, 220, 100], a112_right2: [570, 1190, 220, 100],
    a112_q: [60, 420, 960, 280], a112_sent2: [60, 620, 960, 220], a112_fig: [240, 740, 600, 600], a112_top1: [60, 170, 960, 420], a112_up: [290, 270, 500, 500], a112_dn: [290, 790, 500, 500],
    // A2-01
    a201_a:[60,200,960,190],a201_b:[60,430,960,190],a201_c:[60,660,960,190],a201_d:[60,890,960,300],a201_fig:[290,870,500,420],a201_up:[290,230,500,500],a201_dn:[290,760,500,500],a201_mid:[60,640,960,200],a201_cal:[290,200,500,500],a201_w1:[60,720,960,160],a201_w2:[60,890,960,160],a201_w3:[60,1060,960,160],a201_big:[60,430,960,420],a201_f1:[120,900,360,360],a201_f2:[560,880,400,400],a201_q:[60,420,960,280],a201_sum:[60,890,960,300],a201_top1:[60,170,960,420],a201_n1:[90,200,160,150],a201_r1:[260,200,720,150],a201_n2:[90,420,160,150],a201_r2:[260,420,720,150],a201_n3:[90,640,160,150],a201_r3:[260,640,720,150],a201_n4:[90,860,160,150],a201_r4:[260,860,720,150],a201_n5:[90,1080,160,150],a201_r5:[260,1080,720,150],a201_h1:[60,220,960,130],a201_sc:[190,620,700,660],a201_mid2:[60,640,960,110],a201_top2:[60,460,960,420],a201_one:[60,460,960,110],a201_l:[80,820,480,480],a201_r:[540,820,480,480],
    // A2-02
    a202_line:[90,320,900,900],a202_pl:[170,540,200,200],a202_pr:[710,540,200,200],a202_bl:[60,840,440,150],a202_br:[580,840,440,150],a202_gl:[60,1040,440,200],a202_gr:[580,1040,440,200],a202_a:[60,200,960,190],a202_b:[60,430,960,190],a202_c:[60,660,960,190],a202_d:[60,890,960,190],a202_sum:[60,720,960,400],a202_t:[60,190,960,260],a202_shop:[190,300,700,700],a202_s:[60,940,960,330],a202_q:[60,420,960,280],a202_ans:[60,760,960,260],a202_chair:[140,130,800,800],a202_tick:[290,820,500,500],a202_l:[80,520,480,480],a202_r:[540,520,480,480],a202_il:[90,1100,900,190],a202_one:[60,460,960,420],a202_top1:[60,170,960,420],a202_shop2:[190,720,700,700],a202_help:[60,600,960,130],a202_h1:[60,240,960,120],
    // NS-06
    ns06_tr:[580,560,420,420],
    ns06_tl:[80,560,420,420],
    ns06_mp:[60,450,960,180],
    ns06_tbl:[340,930,400,400],
    ns06_say3:[60,820,960,140],
    ns06_say2:[60,630,960,140],
    ns06_say1:[60,440,960,140],
    ns06_say:[140,440,800,520],
    ns06_af:[560,960,470,280],
    ns06_pr:[580,670,300,300],
    ns06_pl:[200,670,300,300],
    ns06_lr2:[540,1100,480,100],
    ns06_jp:[60,440,960,110],
    ns06_h1:[60,230,960,150],
    ns06_h:[60,190,960,220],ns06_h2:[60,430,960,200],ns06_a:[60,680,960,150],ns06_b:[60,890,960,200],ns06_foot:[60,1070,960,150],ns06_s2:[60,420,960,320],ns06_sent:[60,440,960,520],
    ns06_fig:[220,420,600,600],ns06_mid:[310,660,460,380],ns06_low:[340,930,400,400],ns06_gl:[80,560,420,420],ns06_gr:[580,560,420,420],ns06_ll:[50,960,420,280],ns06_lr:[540,960,480,100],ns06_clk:[650,250,280,280],
    ns06_ql:[100,890,380,380],ns06_qr:[600,890,380,380],ns06_sl:[120,680,360,230],ns06_sr:[600,680,360,230],ns06_sc:[450,680,180,200],ns06_dl:[240,920,120,120],ns06_dr:[720,920,120,120],
    ns06_ml:[40,620,380,220],ns06_eq:[430,620,220,220],ns06_mr:[660,620,380,220],ns06_ul:[520,410,40,40],
    // A2-03
    a203_r1: [60, 180, 960, 300], a203_r2: [60, 550, 960, 300], a203_r3: [60, 920, 960, 300], a203_o2: [60, 620, 960, 170], a203_s13: [60, 830, 960, 260], a203_l1: [60, 250, 960, 180], a203_l2: [60, 590, 960, 180], a203_l3: [60, 930, 960, 180],
    a203_mid: [240, 560, 600, 600], a203_tl: [60, 460, 960, 960], a203_have: [240, 160, 600, 220], a203_plus: [480, 400, 120, 120], a203_been: [60, 540, 960, 230], a203_now: [760, 1000, 260, 140],
    a203_go: [50, 540, 250, 250], a203_back: [50, 790, 250, 250], a203_door: [360, 480, 600, 600],
    a203_ive: [60, 1120, 360, 130], a203_eq: [485, 1130, 110, 110], a203_full: [660, 1120, 360, 130],
    a203_gone: [70, 590, 380, 230], a203_one: [590, 540, 340, 340], a203_be: [70, 950, 380, 230], a203_two: [590, 900, 340, 340],
    a203_sl: [50, 640, 380, 130], a203_se: [485, 650, 110, 110], a203_sr: [650, 640, 380, 130],
    a203_he_eq: [60, 1170, 90, 90], a203_he: [180, 1150, 370, 130], a203_heis: [660, 1150, 360, 130],
    a203_word: [60, 560, 960, 320], a203_gate: [40, 240, 580, 580], a203_tick: [600, 340, 440, 440], a203_ask: [60, 900, 960, 320],
    a203_pod: [90, 440, 900, 300], a203_arrow: [340, 800, 400, 400],
  },
  landscape: {
    // NS-05
    ns05_h:[90,110,1740,180], ns05_mid:[710,270,500,500], ns05_key:[90,300,1740,240], ns05_foot:[90,725,1740,150], ns05_a:[90,310,1740,150], ns05_b:[90,490,1740,150], ns05_c:[90,670,1740,220], ns05_h1:[90,90,840,160], ns05_h2:[990,90,840,160], ns05_many:[730,250,460,460], ns05_l3l:[450,290,300,300], ns05_l3r:[1170,290,300,300], ns05_same:[90,595,1740,130], ns05_noscript:[560,745,800,130], ns05_nopaper:[1360,735,150,150], ns05_word:[90,90,1740,240], ns05_mean:[90,370,1740,170], ns05_gl:[420,560,370,370], ns05_gr:[1130,560,370,370], ns05_gc:[860,640,200,200], ns05_down:[860,640,200,200], ns05_clock:[845,385,225,225], ns05_many_words:[90,650,1740,95], ns05_minute:[90,805,1740,100], ns05_beats:[200,150,700,700], ns05_updown_t:[990,590,840,130], ns05_voice:[1110,100,600,600], ns05_sure:[90,790,1640,140], ns05_sureq:[1330,745,170,170], ns05_small:[90,320,1740,130], ns05_first:[90,480,1740,130], ns05_sit:[660,620,600,180], ns05_sitmark:[855,805,100,100], ns05_nc:[90,290,1740,140], ns05_bigq:[790,450,340,340], ns05_helps:[200,540,600,160], ns05_fails:[1120,540,600,160], ns05_face:[200,320,420,420], ns05_w1:[820,290,900,120], ns05_w2:[820,450,900,120], ns05_w3:[820,610,900,120], ns05_view:[90,770,660,140], ns05_score:[880,770,930,140], ns05_p3:[160,90,1600,120], ns05_ch:[90,200,840,170], ns05_ak:[90,440,840,240], ns05_cp:[120,430,310,310], ns05_ra:[450,440,480,140], ns05_bh:[450,600,480,140], ns05_ft:[990,200,840,170], ns05_fr:[1210,390,400,400], ns05_fb:[990,780,840,140], ns05_ul:[190,45,640,640], ns05_sen:[90,300,1740,220], ns05_pl:[400,540,380,380], ns05_pr:[1140,540,380,380], ns05_pc:[860,630,200,200], ns05_some:[90,80,1740,170], ns05_friends:[780,230,360,360], ns05_never:[90,590,1740,140], ns05_turn:[90,100,840,160], ns05_notsh:[990,100,840,160], ns05_sent:[120,290,1680,330], ns05_cup:[820,660,280,280], ns05_aloud:[90,710,1740,180], ns05_morning_a:[90,310,1740,130], ns05_sun:[800,450,320,320], ns05_morning:[90,775,1740,140], ns05_kl:[420,290,420,420], ns05_kr:[1080,290,420,420], ns05_kinds:[90,740,1740,160], ns05_asha:[220,300,420,420], ns05_card:[760,310,400,400], ns05_idris:[1280,300,420,420], ns05_asha_n:[220,730,420,150], ns05_idris_n:[1280,730,420,150], ns05_read:[660,750,600,150], ns05_hears:[90,80,1740,160], ns05_phone:[800,250,320,320], ns05_ask:[90,590,1740,160], ns05_which:[90,770,1740,150], ns05_next:[1330,480,300,300], ns05_flu_t:[160,85,1600,95], ns05_flu:[90,215,1740,165], ns05_study:[760,290,420,420], ns05_jc:[90,760,1740,140],
    a108_l1: [200, 150, 700, 180], a108_l2: [200, 340, 700, 180], a108_l3: [1020, 150, 700, 180], a108_l4: [1020, 340, 700, 180],
    a108_s1: [160, 570, 1600, 140], a108_s2: [160, 750, 1600, 140], a108_op: [160, 560, 1600, 110],
    a109_long: [90, 540, 1740, 135], a109_top1: [90, 130, 1740, 130], a109_mid: [90, 420, 1740, 130],
    a108_ar: [380, 720, 180, 180], a108_bn: [600, 740, 900, 140], a108_fig: [760, 680, 400, 240], a108_ok: [460, 750, 1000, 170], a108_h: [260, 100, 1400, 180],
    a108_p1: [180, 380, 360, 200], a108_q1: [180, 620, 360, 200],
    a108_p2: [580, 380, 360, 200], a108_q2: [580, 620, 360, 200],
    a108_p3: [980, 380, 360, 200], a108_q3: [980, 620, 360, 200],
    a108_p4: [1380, 380, 360, 200], a108_q4: [1380, 620, 360, 200],
    a108_w1: [160, 240, 1600, 140],
    a108_w2: [160, 410, 1600, 140],
    a108_w3: [160, 580, 1600, 140],
    a107_h: [260, 100, 1400, 180], a107_d1: [350, 560, 400, 360], a107_d2: [1170, 560, 400, 360],
    a107_c1: [200, 340, 700, 190], a107_c2: [1020, 340, 700, 190],
    a109_o1: [90, 110, 1740, 135], a109_o2: [90, 325, 1740, 135], a109_o3: [90, 540, 1740, 135], a109_o4: [90, 745, 1740, 135],
    a107_v1: [60, 360, 880, 140], a107_w1: [200, 540, 640, 170], a107_v2: [980, 360, 880, 140], a107_w2: [1080, 540, 640, 170], a107_opt: [160, 520, 1600, 160], a107_y1: [160, 300, 1600, 160], a107_y2: [160, 520, 1600, 160], a107_y3: [160, 720, 1600, 160],
    a109_r4s: [90, 720, 1740, 150],
    a109_c1: [200, 330, 700, 150], a109_c2: [1020, 330, 700, 150], a109_c3: [200, 530, 700, 150], a109_c4: [1020, 530, 700, 150], a109_c5: [200, 730, 700, 150], a109_c6: [1020, 730, 700, 150],
    a109_r1: [90, 100, 1740, 160], a109_r2: [90, 320, 1740, 160], a109_r3: [90, 540, 1740, 160], a109_r4: [90, 730, 1740, 150],
    a107_s: [90, 310, 1740, 200], a107_s2: [90, 560, 1740, 220], a107_bot: [460, 750, 1000, 140], a107_bot2: [200, 750, 700, 170], a107_ul: [200, 540, 700, 170], a107_ur: [1020, 540, 700, 170], a107_ur2: [1020, 720, 700, 170], a107_f: [710, 520, 500, 430], a107_ph: [1440, 180, 230, 230],
    a106_o: [160, 500, 1150, 180],
    a106_qs: [90, 290, 1740, 180],
    a106_t1: [100, 230, 520, 180], a106_t2: [700, 230, 520, 180], a106_t3: [1300, 230, 520, 180], a106_g1: [100, 430, 520, 400], a106_g2: [700, 430, 520, 400], a106_g3: [1300, 430, 520, 400], a106_top: [810, 300, 300, 300],
    ns01_fig: [760, 540, 400, 380], ns01_say: [60, 320, 1800, 140], ns04_say: [200, 330, 1520, 250], ns03_t: [90, 130, 1740, 150], ns03_p1: [90, 350, 1740, 130], ns03_p2: [90, 560, 1740, 130], ns03_p3: [90, 770, 1740, 130], ns03_c5: [90, 780, 1740, 150], ns03_s: [90, 310, 1740, 140], ns03_wide: [898, 656, 123, 123], ns01_a1: [90, 320, 1100, 150], ns01_b1: [1240, 345, 590, 105], ns01_a2: [90, 520, 1100, 150], ns01_b2: [1240, 548, 590, 105], ns01_a3: [90, 720, 1100, 150], ns01_b3: [1240, 748, 590, 105], ns01_rule1: [920, 455, 80, 80], ns01_rule2: [920, 655, 80, 80], ns01_w: [90, 320, 1740, 160], ns01_fl: [400, 480, 460, 460], ns01_fr: [1060, 480, 460, 460], ns01_u: [90, 120, 1740, 170], ns01_ud: [90, 300, 1740, 150], ns01_s: [90, 520, 1740, 170], ns01_sd: [90, 700, 1740, 150], ns01_r1: [150, 340, 600, 300], ns01_neq: [810, 340, 300, 300], ns01_r2: [1170, 340, 600, 300], ns01_c1: [90, 200, 1740, 160], ns01_c2: [90, 390, 1740, 160], ns01_c3: [90, 560, 1740, 160], ns01_c4: [90, 720, 1740, 160], ns03_beats: [560, 360, 800, 590], ns04_mid: [680, 400, 560, 560],
    a106_l: [200, 340, 700, 190], a106_r: [1020, 340, 700, 190], a106_fl: [350, 560, 400, 360], a106_fr: [1170, 560, 400, 360], a106_q: [1420, 480, 380, 380],
    ns02_l: [200, 340, 700, 190], ns02_r: [1020, 340, 700, 190], ns02_fl: [350, 560, 400, 360], ns02_fr: [1170, 560, 400, 360],
    ns02_key: [160, 100, 1600, 165],
    ns02_h: [160, 80, 1600, 190], ns02_h1: [160, 80, 1600, 190], ns02_mid: [700, 255, 520, 520], ns02_foot: [360, 765, 1200, 125], ns02_big: [610, 170, 700, 700],
    ns02_beats: [610, 200, 700, 700], ns02_top: [180, 330, 420, 180], ns02_bot: [180, 600, 420, 180], ns02_sent: [120, 290, 1680, 320], ns02_under: [730, 560, 460, 460],
    key: [660, 100, 600, 180], text: [90, 310, 1740, 210], fig: [640, 530, 640, 390], sub: [1340, 610, 500, 180],
    hook1: [150, 340, 500, 300], hook2: [710, 340, 500, 300], hook3: [1270, 340, 500, 300],
    key1: [100, 150, 520, 230], fig1: [100, 430, 520, 400], key2: [700, 150, 520, 230], fig2: [700, 430, 520, 400],
    key3: [1300, 150, 520, 230], fig3: [1300, 430, 520, 400],
    title: [660, 70, 600, 170],
    school: [310, 540, 580, 380], workpin: [1020, 640, 220, 260], work: [1250, 660, 580, 220],
    look1: [170, 280, 480, 440], look2: [730, 280, 480, 440], paper: [1360, 280, 420, 440],
    ask: [130, 100, 1180, 220], pick1: [170, 390, 340, 230], pick2: [550, 390, 340, 230], pick3: [930, 390, 340, 230],
    next: [130, 700, 1180, 180], nextarrow: [1400, 690, 320, 260], q1: [160, 290, 1600, 180], q2: [160, 500, 1600, 180], q3: [160, 710, 1600, 180],
    head: [260, 100, 1400, 180], ask1: [160, 170, 1600, 200], ask2: [160, 430, 1600, 200], top: [90, 90, 1740, 210], low: [640, 330, 640, 590], pair1: [100, 340, 840, 320], pair2: [980, 340, 840, 320],
    row2: [120, 350, 820, 180], row3: [980, 350, 820, 180], strip: [560, 350, 800, 800], strip_side: [900, 220, 800, 800], strip_mid: [720, 350, 480, 480],
    figtop: [240, 360, 520, 520], list: [90, 560, 1740, 340], mid: [120, 430, 700, 300], midfig: [960, 350, 600, 570], under: [560, 580, 800, 320],
    big2: [120, 380, 1040, 330], big3: [1260, 380, 500, 330], b1: [120, 460, 520, 260], b2: [700, 460, 520, 260], b3: [1280, 460, 520, 260],
    two1: [400, 550, 400, 370], two2: [1120, 550, 400, 370], sum1: [160, 310, 1100, 180], sum1s: [1300, 310, 400, 180],
    who1: [260, 320, 420, 560], who2: [1240, 320, 420, 560],
    tri1: [280, 430, 360, 400], tri2: [780, 430, 360, 400], tri3: [1280, 430, 360, 400], land: [640, 310, 640, 610], town: [770, 425, 380, 380],
    // A1-12
    a112_r1: [160, 90, 1600, 180], a112_r2: [160, 290, 1600, 190], a112_r3: [160, 510, 1600, 170], a112_r4: [160, 710, 1600, 170],
    a112_than: [760, 110, 400, 200], a112_oval: [660, -90, 600, 600], a112_fork: [860, 350, 200, 200],
    a112_duo: [660, 310, 600, 600], a112_left: [460, 660, 300, 130], a112_right: [1180, 660, 300, 130],
    a112_duo2: [760, 500, 400, 400], a112_left2: [520, 650, 300, 130], a112_right2: [1130, 650, 300, 130],
    a112_q: [90, 320, 1740, 140], a112_sent2: [90, 320, 1740, 200], a112_fig: [685, 400, 550, 550], a112_top1: [90, 110, 1740, 140], a112_up: [280, 260, 600, 600], a112_dn: [1040, 260, 600, 600],
    // A2-01
    a201_a:[160,90,1600,170],a201_b:[160,270,1600,170],a201_c:[160,450,1600,170],a201_d:[160,630,1600,190],a201_fig:[760,610,310,310],a201_up:[280,260,600,600],a201_dn:[1040,260,600,600],a201_mid:[560,330,800,170],a201_cal:[200,240,600,600],a201_w1:[1000,240,700,170],a201_w2:[1000,450,700,170],a201_w3:[1000,660,700,170],a201_big:[90,310,1740,210],a201_f1:[520,540,360,360],a201_f2:[1040,540,400,400],a201_q:[90,320,1740,140],a201_sum:[90,720,1740,150],a201_top1:[90,100,1740,150],a201_n1:[420,100,160,140],a201_r1:[600,100,900,140],a201_n2:[420,270,160,140],a201_r2:[600,270,900,140],a201_n3:[420,440,160,140],a201_r3:[600,440,900,140],a201_n4:[420,610,160,140],a201_r4:[600,610,900,140],a201_n5:[420,780,160,140],a201_r5:[600,780,900,140],a201_h1:[260,100,1400,180],a201_sc:[720,480,480,480],a201_mid2:[90,380,1740,140],a201_top2:[90,330,1740,140],a201_one:[90,320,1740,140],a201_l:[300,440,460,460],a201_r:[1160,440,460,460],
    // A2-02
    a202_line:[410,-20,1100,1100],a202_pl:[620,310,200,200],a202_pr:[1100,310,200,200],a202_bl:[420,590,500,130],a202_br:[1000,590,500,130],a202_gl:[420,760,500,170],a202_gr:[1000,760,500,170],a202_a:[160,110,1600,170],a202_b:[160,320,1600,170],a202_c:[160,530,1600,170],a202_d:[160,740,1600,170],a202_sum:[90,540,1740,240],a202_t:[90,100,1740,150],a202_shop:[660,100,600,600],a202_s:[90,700,1740,220],a202_q:[90,320,1740,140],a202_ans:[90,560,1740,140],a202_chair:[520,150,800,800],a202_tick:[1060,350,500,500],a202_l:[440,290,380,380],a202_r:[1100,290,380,380],a202_il:[660,740,600,170],a202_one:[90,320,1740,140],a202_top1:[90,110,1740,140],a202_shop2:[710,350,500,500],a202_help:[90,320,1740,150],a202_h1:[260,100,1400,180],
    // NS-06
    ns06_tr:[1190,320,360,360],
    ns06_tl:[370,320,360,360],
    ns06_mp:[160,335,1600,140],
    ns06_tbl:[1640,460,240,240],
    ns06_say3:[160,680,1600,140],
    ns06_say2:[160,500,1600,140],
    ns06_say1:[160,320,1600,140],
    ns06_say:[120,290,1680,320],
    ns06_af:[1000,720,700,210],
    ns06_pr:[1150,450,250,250],
    ns06_pl:[520,450,250,250],
    ns06_lr2:[1000,835,700,110],
    ns06_jp:[160,300,1600,150],
    ns06_h1:[160,110,1600,160],
    ns06_h:[160,100,1600,175],ns06_h2:[160,320,1600,160],ns06_a:[160,490,1600,160],ns06_b:[160,680,1600,160],ns06_foot:[160,715,1600,145],ns06_s2:[160,290,1600,200],ns06_sent:[120,315,1680,320],
    ns06_fig:[735,285,400,400],ns06_mid:[790,475,340,225],ns06_low:[820,620,280,280],ns06_gl:[400,400,320,320],ns06_gr:[1200,400,320,320],ns06_ll:[220,720,700,210],ns06_lr:[1000,720,700,110],ns06_clk:[830,330,260,260],
    ns06_ql:[430,610,330,330],ns06_qr:[1160,610,330,330],ns06_sl:[380,500,460,150],ns06_sr:[1080,500,460,150],ns06_sc:[870,480,180,180],ns06_dl:[360,525,100,100],ns06_dr:[1460,525,100,100],
    ns06_ml:[220,400,560,220],ns06_eq:[820,370,280,280],ns06_mr:[1140,400,560,220],ns06_ul:[940,265,40,40],
    // A2-03
    a203_r1: [90, 100, 1740, 220], a203_r2: [90, 380, 1740, 220], a203_r3: [90, 660, 1740, 220], a203_o2: [90, 390, 1740, 190], a203_s13: [90, 540, 1740, 150], a203_l1: [90, 110, 1740, 190], a203_l2: [90, 390, 1740, 190], a203_l3: [90, 670, 1740, 190],
    a203_mid: [700, 340, 540, 540], a203_tl: [360, 40, 1200, 1200], a203_have: [260, 170, 480, 230], a203_plus: [805, 225, 120, 120], a203_been: [960, 170, 760, 230], a203_now: [1420, 670, 260, 140],
    a203_go: [380, 340, 260, 260], a203_back: [380, 610, 260, 260], a203_door: [690, 310, 600, 600],
    a203_ive: [1360, 390, 460, 170], a203_eq: [1530, 590, 120, 120], a203_full: [1360, 730, 460, 170],
    a203_gone: [260, 370, 480, 200], a203_one: [350, 570, 310, 310], a203_be: [1180, 370, 480, 200], a203_two: [1265, 570, 310, 310],
    a203_sl: [430, 340, 420, 150], a203_se: [900, 355, 120, 120], a203_sr: [1070, 340, 420, 150],
    a203_he_eq: [480, 765, 110, 110], a203_he: [620, 740, 440, 160], a203_heis: [1200, 740, 420, 160],
    a203_word: [260, 400, 1400, 320], a203_gate: [330, 90, 640, 640], a203_tick: [1060, 170, 500, 500], a203_ask: [90, 750, 1740, 180],
    a203_pod: [360, 240, 1200, 280], a203_arrow: [760, 520, 400, 400],
  },
}[format];

const isBlank = w => /^_{3,}$/.test(w);    // ___ is 3 caps wide; more underscores, wider
const norm = s => s.toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]/g, '');
const lineWords = n => words.filter(w => w.line === n);
function anchor(a) {                       // "line:word" or "line:word:nth" or "line:^" (first word)
  const [line, word, nth = '1'] = a.split(':');
  const list = lineWords(+line);
  if (word === '^') return list[0];
  const hit = list.filter(w => norm(w.w) === norm(word))[+nth - 1];
  if (!hit) throw new Error(`no word "${word}" #${nth} in line ${line}`);
  return hit;
}

await loadSvgFont('/fonts/EMSDelight.svg');
installDeposit();

const elements = new Map(), report = { free: [], early: [], maxLag: 0, lags: [] };

function add(id, strokes, t0, t1) {
  strokes.forEach(s => bake(s, 1.25));
  elements.set(id, { id, strokes, t0, t1, erase: null, words: [] });
  return elements.get(id);
}
// spread strokes over [t0, t0 + dur] in order, longer strokes taking longer
function schedule(strokes, t0, dur) {
  const cost = s => 18 + Math.sqrt(s.len) * 6, total = strokes.reduce((a, s) => a + cost(s), 0);
  let t = t0;
  for (const s of strokes) { const d = dur * cost(s) / total; s.t0 = t; s.t1 = t + d * .94; t += d; }
}
function wrap(tokens, cap, maxW) {
  const space = cap * .62, width = w => isBlank(w) ? cap * w.length : latinWidth(w, cap);
  const lines = [[]];
  let x = 0;
  for (const w of tokens) {
    const wd = width(w);
    if (lines.at(-1).length && x + space + wd > maxW) { lines.push([]); x = 0; }
    x += (lines.at(-1).length ? space : 0) + wd;
    lines.at(-1).push({ w, wd });
  }
  return { lines, space, fits: lines.every(l => l.reduce((a, t) => a + t.wd, 0) + space * (l.length - 1) <= maxW) };
}
function place(tokens, [x, y, w, h], maxCap) {
  for (let cap = maxCap; cap > 20; cap -= 2) {
    const r = wrap(tokens, cap, w), lh = cap * 1.85, total = cap * 1.35 + lh * (r.lines.length - 1);
    if (!r.fits || total > h) continue;
    if (r.lines.length > 2 && r.lines.at(-1).length === 1) continue;      // no lone last word
    const top = y + (h - total) / 2, out = [];
    r.lines.forEach((line, i) => {
      let X = x + (w - line.reduce((a, t) => a + t.wd, 0) - r.space * (line.length - 1)) / 2;
      for (const t of line) { out.push({ w: t.w, x: X, by: top + cap + i * lh, wd: t.wd, cap }); X += t.wd + r.space; }
    });
    return out;
  }
  throw new Error('text does not fit: ' + tokens.join(' '));
}
function wordStrokes(p, color) {
  const lw = p.cap > 110 ? .085 : .092;
  if (isBlank(p.w)) return [new Stroke([[p.x, p.by + p.cap * .12], [p.x + p.wd, p.by + p.cap * .1]], { w: p.cap * lw, color, wob: 1.2 })];
  const s = writeLatin(p.w, p.x, p.by, p.cap, 0, { lw, color, slant: .06 });
  return [...s];
}

// ───── writes and draws, in order
for (const op of board.ops) {
  if (op.write) {
    const tokens = op.text.split(' ');
    const over = op.over && (() => { const [id, i] = op.over.split('.'); return elements.get(id).words[+i]; })();
    const big = op.size === 'key';
    const placed = over
      ? [{ w: tokens[0], cap: over.cap, by: over.by - (isBlank(over.w) ? over.cap * .1 : 0), x: over.x + (over.wd - latinWidth(tokens[0], over.cap)) / 2, wd: latinWidth(tokens[0], over.cap) }]
      : place(tokens, LAYOUT[op.slot], big ? (format === 'vertical' ? 180 : 140) : (format === 'vertical' ? 128 : 100));
    const spoken = lineWords(op.line);
    let k = op.from ? spoken.indexOf(anchor(`${op.line}:${op.from}`)) : 0;
    const el = add(op.write, [], 0, 0);
    let free = spoken[k].t0, prevEnd = 0;
    placed.forEach((p, i) => {
      const want = isBlank(p.w) ? 'blank' : norm(p.w);
      const j = spoken.findIndex((s, n) => n >= k && norm(s.w) === want);
      const strokes = wordStrokes(p, (op.accent || []).includes(norm(p.w)) ? ACCENT : 'white');
      let t0, dur;
      if (j >= 0) {
        const s = spoken[j]; k = j + 1;
        t0 = Math.max(s.t0, prevEnd);                       // never before the word is said
        const natural = .08 + .075 * p.w.length, room = (spoken[j + 1]?.t0 ?? s.t1 + .4) - s.t0;
        dur = Math.max(.16, Math.min(natural, Math.max(s.t1 - s.t0, room) + .08) - (t0 - s.t0) * .5);
        const lag = t0 + dur - s.t1; report.maxLag = Math.max(report.maxLag, lag); report.lags.push([+lag.toFixed(2), op.line, p.w]);
        if (t0 < s.t0 - 1e-6) report.early.push([op.line, p.w]);
        free = s.t1;
      } else { t0 = Math.max(free, prevEnd); dur = .3; report.free.push([op.line, p.w]); }
      schedule(strokes, t0, dur); prevEnd = t0 + dur;
      strokes.forEach(s => bake(s, 1.25));
      el.words.push({ ...p, strokes });
      el.strokes.push(...strokes);
    });
    el.t0 = el.strokes[0].t0; el.t1 = prevEnd; el.key = big;
  } else if (op.draw) {
    const start = anchor(op.at).t0 + (op.delay || 0), [x, y, w, h] = LAYOUT[op.slot];
    const size = Math.min(w, h), ox = x + (w - size) / 2, oy = y + (h - size) / 2;
    const strokes = FIGURES[op.figure].map(poly => new Stroke(poly.map(([px, py]) => [ox + px * size / 100, oy + py * size / 100]),
      { w: Math.max(5, size * .013), color: op.color || 'white', wob: size * .0035, wav: size * .3, taper: .15 }));
    schedule(strokes, start, op.dur || 1);
    add(op.draw, strokes, start, start + (op.dur || 1));
  } else if (op.strike) {
    const [id, i] = op.strike.split('.'), p = elements.get(id).words[+i];
    const s = new Stroke([[p.x - 10, p.by + p.cap * .18], [p.x + p.wd + 10, p.by - p.cap * 1.05]], { w: p.cap * .075, color: 'white', wob: 1, press: 1 });
    const t0 = anchor(op.at).t1;
    schedule([s], t0, .3);
    add(op.id, [s], t0, t0 + .3);
  }
}
// ───── erases
// A recording can put an erase a moment before the chalk is down. Then the last word, or the drawing, is made faster,
// from the moment it starts, up to twice as fast. More than that is a mistake in board.json.
function hurry(e, at) {
  const tail = e.words.length ? e.words.at(-1).strokes : e.strokes, from = tail[0].t0, rate = (at - from) / (e.t1 - from);
  if (!(rate >= .5)) return false;
  for (const s of tail) { s.t0 = from + (s.t0 - from) * rate; s.t1 = from + (s.t1 - from) * rate; }
  e.t1 = at;
  return true;
}
for (const op of board.ops) {
  if (!op.erase) continue;
  const at = op.at.endsWith(':^') ? anchor(op.at).t0 - LEAD : anchor(op.at).t0;
  const keep = new Set(op.keep || []);
  const targets = op.erase === 'all' ? [...elements.values()].filter(e => e.t0 < at && !e.erase && !keep.has(e.id)) : op.erase.map(name => {
    const [id, i] = name.split('.');
    if (i === undefined) return elements.get(id);
    const el = elements.get(id), p = el.words[+i];         // split one word off its sentence
    el.strokes = el.strokes.filter(s => !p.strokes.includes(s));
    const part = { id: name, strokes: p.strokes, t0: p.strokes[0].t0, t1: p.strokes.at(-1).t1, erase: null, words: [] };
    elements.set(name, part);
    return part;
  });
  const group = { at, box: null };
  for (const e of targets) {
    if (e.t1 > at + 1e-3 && !hurry(e, at)) throw new Error(`erase at ${at.toFixed(2)} cuts ${e.id}, finished at ${e.t1.toFixed(2)}`);
    e.erase = group;
    for (const s of e.strokes) {
      const { x0, y0, W: sw, H: sh, R } = s.sprite, b = [x0, y0, x0 + sw / R, y0 + sh / R];
      group.box = group.box ? [Math.min(group.box[0], b[0]), Math.min(group.box[1], b[1]), Math.max(group.box[2], b[2]), Math.max(group.box[3], b[3])] : b;
    }
  }
}

// ───── burned-in English subtitles: only for what the board is not writing
const SUB = format === 'vertical' ? { px: 52, maxW: 860, rows: 2, bottom: 1480 } : { px: 40, maxW: 1600, rows: 1, bottom: 1040 };
SUB.lh = SUB.px * 1.3; SUB.font = `bold ${SUB.px}px Arial, sans-serif`;
const measure = new OffscreenCanvas(8, 8).getContext('2d'); measure.font = SUB.font;
function rows(list) {
  const out = [''];
  for (const w of list) {
    const next = out.at(-1) ? out.at(-1) + ' ' + w.w : w.w;
    if (out.at(-1) && measure.measureText(next).width > SUB.maxW) out.push(w.w); else out[out.length - 1] = next;
  }
  return out;
}
function cut(list) {                       // too long for the box: split at the comma nearest the middle
  if (rows(list).length <= SUB.rows) return [list];
  const mid = list.length / 2, commas = list.map((w, i) => w.w.endsWith(',') ? i + 1 : 0).filter(i => i > 1 && i < list.length - 1);
  const at = commas.sort((a, b) => Math.abs(a - mid) - Math.abs(b - mid))[0] ?? Math.ceil(mid);
  return [...cut(list.slice(0, at)), ...cut(list.slice(at))];
}
const sentences = [[]];
words.forEach((w, i) => {
  sentences.at(-1).push(w);
  if (/[.?!]$/.test(w.w) || words[i + 1]?.line !== w.line) sentences.push([]);
});
sentences.pop();
function onBoard(list) {                   // more than 60 % of the sentence is chalk on the board right then
  const t0 = list[0].t0, t1 = list.at(-1).t1;
  const seen = new Set([...elements.values()].filter(e => !e.key && e.t0 < t1 && (!e.erase || e.erase.at > t0))
    .flatMap(e => e.words.map(p => isBlank(p.w) ? 'blank' : norm(p.w))));
  return list.filter(w => seen.has(norm(w.w))).length / list.length > .6;
}
const cues = sentences.flatMap(list => {
  const hidden = onBoard(list);
  return (hidden ? [list] : cut(list)).map(part => ({ line: part[0].line, t0: part[0].t0, t1: part.at(-1).t1, text: part.map(w => w.w).join(' '), rows: rows(part), hidden }));
});
cues.forEach((c, i) => { const next = cues[i + 1]?.t0 ?? c.t1 + TAIL; c.end = next - c.t1 < .6 ? next : c.t1 + .4; });

// chalk under a subtitle box, checked for every cue that is shown
const overlaps = [];
for (const c of cues.filter(c => !c.hidden)) {
  c.box = (() => {
    const w = Math.max(...c.rows.map(r => measure.measureText(r).width)) + 56, h = c.rows.length * SUB.lh + 28;
    return [(W - w) / 2, SUB.bottom - h, w, h];
  })();
  const [x, y, w, h] = c.box;
  for (const e of elements.values()) {
    if (!(e.t0 < c.end && (!e.erase || e.erase.at > c.t0))) continue;
    if (e.strokes.some(s => { const p = s.sprite; return p.x0 < x + w && p.x0 + p.W / p.R > x && p.y0 < y + h && p.y0 + p.H / p.R > y; })) overlaps.push([+c.t0.toFixed(1), e.id, c.text]);
  }
}
function drawSubtitle(t) {
  const c = cues.find(c => !c.hidden && t >= c.t0 && t < c.end);
  if (!c) return;
  const [x, y, w, h] = c.box;
  ctx.fillStyle = 'rgba(8,24,16,.62)'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 18); ctx.fill();
  ctx.font = SUB.font; ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  c.rows.forEach((r, i) => ctx.fillText(r, W / 2, y + 14 + SUB.lh * (i + .5)));
}

// ───── the board itself, baked once
const bg = new OffscreenCanvas(W, H);
{
  const c = bg.getContext('2d'), F = 26;
  c.fillStyle = theme.slate; c.fillRect(0, 0, W, H);
  for (let i = 0; i < 70; i++) {                              // very slow mottling
    const x = (i * 613.7) % W, y = (i * 1291.3) % H, r = 140 + (i * 77) % 260;
    const g = c.createRadialGradient(x, y, 0, x, y, r), a = i % 2 ? '255,255,255,.010' : `0,0,0,${theme.shade}`;
    g.addColorStop(0, `rgba(${a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  }
  c.globalAlpha = .16; c.globalCompositeOperation = 'soft-light';
  c.fillStyle = c.createPattern(grainTile(), 'repeat'); c.fillRect(0, 0, W, H);
  c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  c.lineWidth = F * 2; c.strokeStyle = theme.wood; c.strokeRect(0, 0, W, H);
  c.lineWidth = 4; c.strokeStyle = theme.edge; c.strokeRect(F, F, W - 2 * F, H - 2 * F);
}

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d'), layer = new OffscreenCanvas(W, H), lx = layer.getContext('2d');

window.render = t => {
  ctx.drawImage(bg, 0, 0);
  const wiping = new Map();
  for (const e of elements.values()) {
    if (!e.erase || t < e.erase.at) e.strokes.forEach(s => drawStroke(ctx, s, t));
    else if (t < e.erase.at + ERASE) (wiping.get(e.erase) || wiping.set(e.erase, []).get(e.erase)).push(e);
  }
  for (const [g, list] of wiping) {                          // one soft pass, left to right
    lx.clearRect(0, 0, W, H);
    list.forEach(e => e.strokes.forEach(s => drawStroke(lx, s, t)));
    const [x0, y0, x1, y1] = g.box, u = (t - g.at) / ERASE, soft = 140, front = x0 + (x1 - x0 + soft) * u * u * (3 - 2 * u);
    const grad = lx.createLinearGradient(front - soft, 0, front, 0);
    grad.addColorStop(0, 'rgba(0,0,0,1)'); grad.addColorStop(1, 'rgba(0,0,0,0)');
    lx.globalCompositeOperation = 'destination-out';
    lx.fillStyle = grad; lx.fillRect(front - soft, y0, soft, y1 - y0);
    lx.fillStyle = '#000'; lx.fillRect(x0 - 2, y0, Math.max(0, front - soft - x0 + 2), y1 - y0);
    lx.globalCompositeOperation = 'source-over';
    ctx.drawImage(layer, 0, 0);
  }
  drawSubtitle(t);
};
window.DUR = words.at(-1).t1 + TAIL;
// what the chalk does and when, for the sound track (sfx.mjs)
window.SFX = {
  duration: window.DUR,
  strokes: [...elements.values()].flatMap(e => e.strokes.map(s => ({ t0: s.t0, t1: s.t1, len: s.len }))),
  erases: [...new Set([...elements.values()].map(e => e.erase).filter(Boolean))].map(g => ({ t0: g.at, t1: g.at + ERASE })),
};
window.REPORT = report;
window.CUES = cues.map(({ line, t0, end, text, hidden }) => ({ line, t0, end, text, hidden }));
window.OVERLAPS = overlaps;
window.READY = true;
