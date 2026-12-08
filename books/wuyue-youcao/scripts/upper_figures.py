#!/usr/bin/env python3
"""
Dispersed paragraph-level illustration mapping for 《五岳游草（上册）》 (Volumes 1-4).
Every image is a genuine historical woodblock map or an authentic 1870s-1920s archival B&W photograph:
  - 清康熙原刊本《五岳游草》木刻山川图 / 明嘉靖《广舆图》 / 清乾隆《登封县志》
  - 托马斯·查尔德 (Thomas Child, 1870s)
  - 恩斯特·柏石曼 (Ernst Boerschmann, 1906-1909 fieldwork)
  - 爱德华·沙畹 (Édouard Chavannes, 1907 fieldwork)
  - 威廉·埃德加·盖洛 (William Edgar Geil, 1919-1926, The Sacred 5 of China)
  - 唐纳德·曼尼 (Donald Mennie, 1920s)
  - 常盘大定、关野贞《支那文化史蹟》(1920s)

Invariant: NO paragraph has more than 2 archival images (dispersed smoothly across natural scene transitions).
Captions intentionally omit figure numbers (no '图一：').
"""

UPPER_FIGURES = {
    # 卷一 · 02 岱游记 (12 paras: 0..11)
    "vol01_02_daiyouji": {
        0: [
            ("map_daiyue.jpg", "《岱岳图》：清康熙刻本《五岳游草》原刊版画山川图，标绘泰山自岱庙、南天门至玉皇顶诸峰胜迹"),
        ],
        1: [
            ("tai_01_daimiao_fang.jpg", "泰安岱庙坊旧影（1907年，法国汉学家沙畹摄）"),
            ("tai_02_daimiao_hanbai.jpg", "岱庙庭院古柏旧影（1907年，沙畹摄）"),
        ],
        2: [
            ("tai_03_daizongfang.jpg", "泰山登道起点岱宗坊旧影（1907年，沙畹摄）"),
            ("geil_tai_01_huimaling.jpg", "泰山回马岭古道旧影（1919年5月，美国探险家盖洛摄）"),
        ],
        3: [
            ("tai_04_kuaihuosanli.jpg", "泰山快活三里山径旧影（1907年，沙畹摄）"),
            ("geil_tai_02_zhongtianmen.jpg", "泰山中天门坊旧影（1920年代，载盖洛《中国五岳》）"),
        ],
        4: [
            ("tai_05_shibapan.jpg", "泰山十八盘陡道旧影，两侧峰崖如双阙夹束（1907年，沙畹摄）"),
            ("tai_06_nantianmen.jpg", "仰望泰山南天门石阶旧影（1907年，沙畹摄）"),
        ],
        5: [
            ("tai_08_wuzibei_yuhuang.jpg", "泰山玉皇顶与无字碑旧影（1907年，沙畹摄）"),
            ("tai_07_bixiaci.jpg", "泰山碧霞祠及绝顶群峰旧影（1907年，沙畹摄）"),
        ],
        6: [
            ("geil_tai_03_sheshenya.jpg", "泰山舍身崖（爱身崖）旧影（1919–1926年，盖洛摄）"),
        ],
        7: [
            ("map_lingyan.jpg", "《灵岩图》：清康熙刻本《五岳游草》原刊版画，绘长清灵岩寺千佛殿、辟支塔与群峰环抱之势"),
        ],
        8: [
            ("boer_lingyan_01_pan.jpg", "山东长清灵岩寺全景与宋代辟支塔旧影（1906–1909年，德国建筑学家柏石曼摄）"),
        ],
        9: [
            ("boer_lingyan_02_luohan.jpg", "长清灵岩寺千佛殿宋代罗汉彩塑旧影（1906–1909年，柏石曼摄）"),
        ],
        10: [
            ("boer_lingyan_03_pagodas.jpg", "长清灵岩寺历代高僧墓塔林旧影（1906–1909年，柏石曼摄）"),
        ],
    },

    # 卷一 · 03 华游记 (13 paras: 0..12)
    "vol01_03_huayouji": {
        0: [
            ("map_huayue.jpg", "《华岳图》：清康熙刻本《五岳游草》原刊版画，绘西岳华山自西岳庙、青柯坪、苍龙岭至莲花诸峰"),
            ("hua_01_distant_view.jpg", "自华阴西岳庙远望西岳华山群峰旧影（1920年代，《支那文化史蹟》）"),
        ],
        1: [
            ("geil_hua_01_distant_cedars.jpg", "自古柏道远望七月西岳华山旧影（1919–1926年，盖洛摄）"),
            ("geil_hua_02_yuquanyuan.jpg", "华山峪口玉泉院陈希夷祠道士旧影（1919–1926年，盖洛摄）"),
        ],
        2: [
            ("geil_hua_03_stone_boat.jpg", "华山玉泉院石船旧影（1919–1926年，盖洛摄）"),
        ],
        3: [
            ("geil_hua_04_qianchichuang_map.jpg", "华山千尺幢与百尺峡古刻山图（载1926年盖洛《中国五岳》）"),
        ],
        4: [
            ("geil_hua_05_beifeng_view.jpg", "自华山北峰仰望苍龙岭险道旧影（1920年代，林德尔夫人摄）"),
        ],
        5: [
            ("geil_hua_07_canglongling_map.jpg", "华山苍龙岭“韩退之投书处”古刻山图（载1926年盖洛《中国五岳》）"),
            ("geil_hua_08_canglongling_photo.jpg", "华山苍龙岭险道旧影（1920年代，载盖洛《中国五岳》）"),
        ],
        6: [
            ("geil_hua_06_cliff_chains.jpg", "华山千仞绝壁铁索栈道旧影（1920年代，载盖洛《中国五岳》）"),
        ],
        8: [
            ("geil_hua_09_nanfeng_ascent.jpg", "华山南峰绝壁石阶登道旧影（1919–1926年，盖洛摄）"),
        ],
        9: [
            ("geil_hua_10_nantianmen.jpg", "华山南峰南天门旧影（1920年代，载盖洛《中国五岳》）"),
        ],
        10: [
            ("geil_hua_11_xifeng_mist.jpg", "七月云雾中的华山西峰莲花峰绝顶旧影（1919–1926年，盖洛摄）"),
        ],
        11: [
            ("hua_02_xiyuemiao_eaves.jpg", "华阴西岳庙万寿阁飞檐斗拱旧影（1920年代，《支那文化史蹟》）"),
            ("hua_03_xiyuemiao_stele.jpg", "华阴西岳庙古碑旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷一 · 04 衡游记 (7 paras: 0..6)
    "vol01_04_hengyouji": {
        0: [
            ("map_hengyue_s.jpg", "《衡岳图》：清康熙刻本《五岳游草》原刊版画，绘南岳衡山七十二峰与洞庭湘水之势"),
            ("hengs_01_nanyuemiao_view.jpg", "湖南衡山南岳庙远望全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        1: [
            ("hengs_02_nanyuemiao_gate.jpg", "南岳庙棂星门“天下南岳”石坊旧影（1920年代，《支那文化史蹟》）"),
            ("hengs_03_nanyuemiao_hall.jpg", "南岳庙圣帝正殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        2: [
            ("geil_hengs_02_pilgrim_path.jpg", "南岳衡山登山古道石阶旧影（1919–1926年，盖洛摄）"),
            ("hengs_05_zhushengsi_hall.jpg", "南岳祝圣寺大雄宝殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        3: [
            ("geil_hengs_01_nantianmen.jpg", "南岳衡山南天门旧影（1919–1926年，盖洛摄）"),
        ],
        4: [
            ("hengs_06_zhushengsi_gate.jpg", "南岳祝圣寺古山门旧影（1920年代，《支那文化史蹟》）"),
        ],
        5: [
            ("hengs_07_shitou_pagoda.jpg", "南岳南台寺唐石头希迁禅师见相塔旧影（1920年代，《支那文化史蹟》）"),
            ("hengs_04_nanyuemiao_yushulou.jpg", "南岳庙御书楼旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷一 · 05 恒游记 (6 paras: 0..5)
    "vol01_05_hengyouji_n": {
        0: [
            ("map_hengyue_n.jpg", "《恒岳图》：清康熙刻本《五岳游草》原刊版画，绘浑源州城与北岳恒山北岳庙、飞石窟诸胜"),
        ],
        1: [
            ("geil_hengn_01_paifang.jpg", "北岳恒山山麓第一牌坊“神功宜运”旧影（1919–1926年，盖洛摄）"),
            ("geil_hengn_02_hengshan_view.jpg", "六月北岳恒山山道与远峰旧影（1919–1926年，盖洛摄）"),
        ],
        2: [
            ("geil_hengn_03_pilgrim_path.jpg", "北岳恒山半山朝圣古道旧影（1919–1926年，盖洛摄）"),
            ("geil_hengn_04_courtyard.jpg", "北岳恒山山腰古刹庭院旧影（1919–1926年，盖洛摄）"),
        ],
        4: [
            ("geil_hengn_05_xuankongsi_woodcut.jpg", "北岳恒山悬空寺古木刻版画（载1926年盖洛《中国五岳》）"),
        ],
    },

    # 卷二 · 01 西征历 (10 paras: 0..9)
    "vol02_01_xizhengli": {
        2: [
            ("map_lianghe.jpg", "《两河图》：清康熙刻本《五岳游草》原刊版画，标绘太行山东麓、漳河、邺下与铜雀台古迹"),
        ],
        5: [
            ("map_guanzhong.jpg", "《关中图》：清康熙刻本《五岳游草》原刊版画，绘黄河三门、潼关至渭水关中形胜"),
        ],
    },

    # 卷二 · 02 西山游记 (9 paras: 0..8)
    "vol02_02_xishanyouji": {
        0: [
            ("map_xishan.jpg", "《西山图》：清康熙刻本《五岳游草》原刊版画，绘北京西郊西湖、玉泉山、香山与碧云寺一带"),
        ],
        1: [
            ("mennie_xishan_bridge.jpg", "北京西郊昆明湖（古西湖）长桥与玉泉山远景旧影（1920年代，英国摄影师唐纳德·曼尼摄）"),
        ],
        2: [
            ("child_yuanmingyuan.jpg", "北京西郊圆明园遗址旧影（1870年代，英国摄影师托马斯·查尔德摄）"),
        ],
        5: [
            ("boer_xishan_01_biyun_pan.jpg", "北京西山碧云寺全景与远山旧影（1906–1909年，柏石曼摄）"),
            ("boer_xishan_02_biyun_steps.jpg", "北京西山碧云寺金刚宝座塔石阶旧影（1906–1909年，柏石曼摄）"),
        ],
        6: [
            ("boer_xishan_03_biyun_pines.jpg", "碧云寺苍松掩映间的金刚宝座塔旧影（1906–1909年，柏石曼摄）"),
            ("boer_xishan_04_biyun_carving.jpg", "碧云寺金刚宝座塔汉白玉塔座浮雕旧影（1906–1909年，柏石曼摄）"),
        ],
        7: [
            ("boer_xishan_05_biyun_stupa.jpg", "碧云寺金刚宝座塔顶五小塔旧影（1906–1909年，柏石曼摄）"),
        ],
    },

    # 卷二 · 03 谒阙里记 (8 paras: 0..7)
    "vol02_03_yequeliji": {
        0: [
            ("map_konglin.jpg", "《孔林图》：清康熙刻本《五岳游草》原刊版画，绘曲阜城郭、孔庙与孔林形胜"),
        ],
        2: [
            ("qufu_01_dachengdian.jpg", "山东曲阜孔庙大成殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        3: [
            ("qufu_02_xingtan.jpg", "曲阜孔庙杏坛旧影（1920年代，《支那文化史蹟》）"),
        ],
        4: [
            ("qufu_03_shouzhigui.jpg", "曲阜孔庙大成门前先师手植桧旧影（1920年代，《支那文化史蹟》）"),
        ],
        5: [
            ("qufu_05_yanmiao.jpg", "曲阜颜庙复圣殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        6: [
            ("qufu_04_konglin_tomb.jpg", "曲阜孔林大成至圣文宣王墓旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷二 · 04 游梁记 (11 paras: 0..10)
    "vol02_04_youliangji": {
        6: [
            ("liang_01_fanta.jpg", "河南开封繁塔（北宋天清寺塔）旧影（1920年代，《支那文化史蹟》）"),
        ],
        8: [
            ("liang_03_xiangguosi.jpg", "开封大相国寺罗汉殿旧影（1920年代，《支那文化史蹟》）"),
            ("liang_02_tieta.jpg", "河南开封铁塔（北宋开宝寺琉璃塔）旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷三 · 01 吴游纪行 (24 paras: 0..23)
    "vol03_01_wuyoujixing": {
        0: [
            ("map_sanwu.jpg", "《三吴图》：清康熙刻本《五岳游草》原刊版画，绘太湖流域水网与三吴名山胜景"),
        ],
        2: [
            ("boer_jiaxing_santa.jpg", "浙江嘉兴运河三塔旧影（1906–1909年，柏石曼摄）"),
        ],
        4: [
            ("map_wumen.jpg", "《吴门图》：清康熙刻本《五岳游草》原刊版画，绘姑苏城外虎丘、天平山诸胜"),
            ("wu_10_tianpingshan.jpg", "苏州城外天平山白云寺旧影（1920年代，《支那文化史蹟》）"),
        ],
        5: [
            ("wu_09_huqiu_jianchi.jpg", "苏州虎丘剑池摩崖石刻旧影（1920年代，《支那文化史蹟》）"),
        ],
        6: [
            ("wu_06_huqiu_yunyan.jpg", "苏州虎丘云岩寺远景旧影（1920年代，《支那文化史蹟》）"),
        ],
        7: [
            ("wu_07_huqiu_pagoda.jpg", "苏州虎丘云岩寺宋代砖塔旧影（1920年代，《支那文化史蹟》）"),
            ("boer_huqiu_02_summit.jpg", "苏州虎丘山顶云岩寺遗址与虎丘塔旧影（1906–1909年，柏石曼摄）"),
        ],
        8: [
            ("wu_08_huqiu_shenggong.jpg", "虎丘生公讲台及点头石旧影（1920年代，《支那文化史蹟》）"),
        ],
        9: [
            ("boer_huqiu_01_pan.jpg", "自苏州虎丘山远眺天平山、灵岩山全景旧影（1906–1909年，柏石曼摄）"),
        ],
        13: [
            ("map_jingkou.jpg", "《京口三山图》：清康熙刻本《五岳游草》原刊版画，绘大江之中金山、焦山与北固山浮玉之势"),
            ("wu_02_jinshan_pan.jpg", "江苏镇江金山江天禅寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        14: [
            ("wu_01_jinshan_tower.jpg", "镇江金山寺藏经楼与慈寿塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        15: [
            ("wu_03_ganlusi_pan.jpg", "镇江北固山甘露寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        16: [
            ("wu_04_jiaoshan_hall.jpg", "镇江焦山定慧寺大雄宝殿旧影（1920年代，《支那文化史蹟》）"),
            ("wu_05_yiheming_rubbing.jpg", "焦山定慧寺《瘗鹤铭》残碑旧拓（1920年代，《支那文化史蹟》）"),
        ],
        21: [
            ("jh_01_zhiyuansi_pan.jpg", "安徽九华山祗园寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        22: [
            ("jh_02_zhiyuansi_gate.jpg", "九华山祗园寺山门旧影（1920年代，《支那文化史蹟》）"),
            ("jh_03_tiantaifeng.jpg", "九华山天台峰石径旧影（1920年代，《支那文化史蹟》）"),
        ],
        23: [
            ("jh_04_jiuhua_summit.jpg", "九华山绝顶峰峦旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷三 · 02 留都述游 (12 paras: 0..11)
    "vol03_02_liudushuyou": {
        0: [
            ("map_jinling.jpg", "《金陵图》：清康熙刻本《五岳游草》原刊版画，绘明代南京城郭、钟山、鸡鸣山与大江形胜"),
        ],
        1: [
            ("nj_07_jimingsi_front.jpg", "南京鸡鸣寺（古同泰寺）前景旧影（1920年代，《支那文化史蹟》）"),
            ("nj_08_jimingsi_pan.jpg", "南京鸡鸣寺依山全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        2: [
            ("nj_01_zhongshan_from_jiming.jpg", "自南京鸡鸣寺远望钟山全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        3: [
            ("nj_02_linggusi_view.jpg", "南京清凉山清凉寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        4: [
            ("nj_10_xiaoling_front.jpg", "南京钟山明孝陵前景旧影（1920年代，《支那文化史蹟》）"),
            ("nj_03_xiaoling_stele.jpg", "南京明孝陵神功圣德碑旧影（1920年代，《支那文化史蹟》）"),
        ],
        5: [
            ("nj_11_xiaoling_huabiao.jpg", "明孝陵神道石华表旧影（1920年代，《支那文化史蹟》）"),
            ("nj_13_xiaoling_elephant.jpg", "明孝陵神道石象旧影（1920年代，《支那文化史蹟》）"),
        ],
        6: [
            ("nj_12_xiaoling_camel.jpg", "明孝陵神道石骆驼旧影（1920年代，《支那文化史蹟》）"),
        ],
        7: [
            ("nj_09_linggusi_real.jpg", "南京钟山东麓灵谷寺（开善寺）大殿旧影（1920年代，《支那文化史蹟》）"),
            ("nj_15_qixia_pagoda.jpg", "南京摄山栖霞寺南唐舍利塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        8: [
            ("nj_05_yuhuatai.jpg", "南京聚宝门外雨花台旧影（1920年代，《支那文化史蹟》）"),
            ("nj_06_gaozuosi.jpg", "南京雨花台高座寺旧影（1920年代，《支那文化史蹟》）"),
        ],
        9: [
            ("nj_14_niushou_pujue.jpg", "南京牛首山普觉寺远景旧影（1920年代，《支那文化史蹟》）"),
            ("nj_04_niushou_pagoda.jpg", "南京牛首山弘觉寺砖塔旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷三 · 03 游武林湖山六记 (35 paras: 0..34)
    "vol03_03_wulin": {
        0: [
            ("map_xihu.jpg", "《西湖图》：清康熙刻本《五岳游草》原刊版画，绘杭州西湖孤山、苏堤、南北高峰与飞来峰全景"),
        ],
        4: [
            ("boer_xihu_01_lake_view.jpg", "杭州西湖长堤湖山远景旧影（1906–1909年，柏石曼摄）"),
        ],
        6: [
            ("xihu_02_linhejing_tomb.jpg", "西湖孤山北宋隐士林和靖墓旧影（1920年代，《支那文化史蹟》）"),
            ("boer_xihu_04_wenlange.jpg", "杭州西湖孤山文澜阁藏书楼内景旧影（1906–1909年，柏石曼摄）"),
        ],
        7: [
            ("xihu_01_fangheting.jpg", "杭州西湖孤山放鹤亭旧影（1920年代，《支那文化史蹟》）"),
        ],
        8: [
            ("xihu_14_yuewangmiao.jpg", "杭州西湖栖霞岭麓岳鄂王庙旧影（1920年代，《支那文化史蹟》）"),
            ("boer_xihu_02_lingyin_valley.jpg", "杭州西湖岳王坟全景旧影（1906–1909年，柏石曼摄）"),
        ],
        9: [
            ("xihu_15_yuefei_tomb.jpg", "杭州岳王庙西岳飞墓与岳云墓旧影（1920年代，《支那文化史蹟》）"),
        ],
        10: [
            ("xihu_03_jiuquqiao.jpg", "杭州西湖孤山南麓先贤祠九曲桥水榭旧影（1920年代，《支那文化史蹟》）"),
        ],
        13: [
            ("xihu_08_jingcisi_hall.jpg", "杭州南屏山下净慈寺大殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        14: [
            ("boer_xihu_leifengta.jpg", "杭州西湖南屏山雷峰塔倒塌前珍稀旧影（1906–1909年，柏石曼摄）"),
            ("xihu_04_leifengta.jpg", "杭州西湖雷峰塔1924年倒塌前残影（1920年代初，《支那文化史蹟》）"),
        ],
        19: [
            ("xihu_05_baochuta.jpg", "杭州宝石山顶保俶塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        21: [
            ("xihu_09_shangtianzhu.jpg", "杭州三天竺上天竺寺大殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        22: [
            ("xihu_07_feilaifeng_ligong.jpg", "杭州飞来峰前理公之塔旧影（1920年代，《支那文化史蹟》）"),
            ("xihu_11_feilaifeng_cave.jpg", "飞来峰龙泓洞摩崖石窟旧影（1920年代，《支那文化史蹟》）"),
        ],
        23: [
            ("xihu_06_lingyinsi_hall.jpg", "杭州灵隐寺大殿旧影（1920年代，《支那文化史蹟》）"),
            ("boer_xihu_03_yunlin_pagoda.jpg", "杭州灵隐寺（云林寺）石塔旧影（1906–1909年，柏石曼摄）"),
        ],
        24: [
            ("xihu_12_feilaifeng_mile.jpg", "飞来峰南宋大肚弥勒摩崖造像旧影（1920年代，《支那文化史蹟》）"),
        ],
        29: [
            ("xihu_10_liuheta.jpg", "杭州钱塘江畔六和塔全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        32: [
            ("xihu_13_wushan_chenghuang.jpg", "杭州城中吴山城隍庙古戏台旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷三 · 04 白岳游记 (4 paras: 0..3)
    "vol03_04_baiyue": {
        0: [
            ("map_baiyue.jpg", "《白岳图（一名齐云）》：清康熙刻本《五岳游草》原刊版画，绘徽州白岳齐云山丹崖道观之胜"),
        ],
    },

    # 卷四 · 01 越游记 (42 paras: 0..41)
    "vol04_01_yueyouji": {
        0: [
            ("map_liangyue.jpg", "《两越总图》：清康熙刻本《五岳游草》原刊版画，绘钱塘江以东浙东两越山川脉络"),
        ],
        4: [
            ("map_xuedou.jpg", "《雪窦图（四明附）》：清康熙刻本《五岳游草》原刊版画，绘奉化雪窦山与四明群峰"),
        ],
        5: [
            ("yue_06_xuedousi.jpg", "浙江奉化雪窦寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        10: [
            ("yue_14_ayuwangsi_pan.jpg", "浙江宁波玉几山阿育王寺全景旧影（1920年代，《支那文化史蹟》）"),
            ("yue_08_ayuwangsi_sheli.jpg", "宁波阿育王寺舍利殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        11: [
            ("yue_07_ayuwangsi_hall.jpg", "宁波阿育王寺天王殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        13: [
            ("yue_15_putuo_chaoyin.jpg", "浙江东海普陀山潮音洞旧影（1920年代，《支那文化史蹟》）"),
            ("yue_16_putuo_pantuo.jpg", "普陀山盘陀石旧影（1920年代，《支那文化史蹟》）"),
        ],
        14: [
            ("yue_17_putuo_pujisi.jpg", "普陀山普济寺大殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        17: [
            ("map_yuxue.jpg", "《禹穴图》：清康熙刻本《五岳游草》原刊版画，绘会稽山禹穴、鉴湖一带形胜"),
            ("yue_11_yumiao_bianshi.jpg", "会稽大禹陵窆石亭与窆石旧影（1920年代，《支那文化史蹟》）"),
        ],
        18: [
            ("yue_01_yuling.jpg", "浙江绍兴会稽山大禹陵旧影（1920年代，《支那文化史蹟》）"),
            ("yue_02_yubei.jpg", "会稽禹陵禹碑亭旧影（1920年代，《支那文化史蹟》）"),
        ],
        19: [
            ("yue_10_yumiao_arch.jpg", "会稽山麓大禹庙石坊旧影（1920年代，《支那文化史蹟》）"),
            ("yue_12_yumiao_hall.jpg", "绍兴大禹庙正殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        20: [
            ("yue_09_kuaiji_xianglu.jpg", "浙江绍兴会稽山香炉峰远景旧影（1920年代，《支那文化史蹟》）"),
        ],
        21: [
            ("yue_03_lanting_gate.jpg", "绍兴兰亭山门旧影（1920年代，《支那文化史蹟》）"),
            ("yue_13_lanting_liushang.jpg", "绍兴兰亭流觞亭旧影（1920年代，《支那文化史蹟》）"),
        ],
        22: [
            ("yue_04_lanting_stele.jpg", "绍兴兰亭御碑旧影（1920年代，《支那文化史蹟》）"),
            ("yue_05_song_mausoleum.jpg", "绍兴会稽南宋帝陵遗迹旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷四 · 02 入天台山志 (21 paras: 0..20)
    "vol04_02_tiantai": {
        0: [
            ("map_tiantai.jpg", "《天台图》：清康熙刻本《五岳游草》原刊版画，绘天台山国清寺、华顶峰、石梁飞瀑诸胜"),
            ("tt_03_tiantai_view.jpg", "浙江天台山群峰远景旧影（1920年代，《支那文化史蹟》）"),
        ],
        1: [
            ("tt_12_chichengshan.jpg", "天台山南门户赤城山全景旧影（1920年代，《支那文化史蹟》）"),
            ("tt_13_chicheng_tower.jpg", "天台赤城山顶古梁妃塔（隋塔）旧影（1920年代，《支那文化史蹟》）"),
        ],
        2: [
            ("tt_01_guoqingsi_pagodas.jpg", "浙江天台山国清寺隋塔与七佛塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        3: [
            ("tt_04_guoqingsi_hall.jpg", "天台山国清寺大雄宝殿旧影（1920年代，《支那文化史蹟》）"),
        ],
        4: [
            ("tt_02_guoqingsi_suitower.jpg", "天台山国清寺九级隋塔近景旧影（1920年代，《支那文化史蹟》）"),
        ],
        5: [
            ("tt_05_zhenjuesi_hall.jpg", "天台山佛陇真觉寺（智者塔院）大殿旧影（1920年代，《支那文化史蹟》）"),
            ("tt_06_zhizhe_pagoda.jpg", "天台佛陇真觉寺隋智者大师真身塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        7: [
            ("tt_07_huadingfeng.jpg", "天台山绝顶华顶峰旧影（1920年代，《支那文化史蹟》）"),
            ("tt_14_taibaitang.jpg", "天台华顶峰太白堂遗址旧影（1920年代，《支那文化史蹟》）"),
        ],
        13: [
            ("tt_11_wanniansi_pan.jpg", "天台山八峰环抱中的万年寺全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        14: [
            ("tt_09_shiliang_top.jpg", "天台山天生石梁（石桥）近景旧影（1920年代，《支那文化史蹟》）"),
        ],
        15: [
            ("tt_10_shiliang_falls.jpg", "天台山石梁飞瀑全景旧影（1920年代，《支那文化史蹟》）"),
        ],
        16: [
            ("tt_08_fangguangsi.jpg", "天台山石梁上方中方广寺旧影（1920年代，《支那文化史蹟》）"),
        ],
    },

    # 卷四 · 03 游雁宕记 (12 paras: 0..11)
    "vol04_03_yandang": {
        0: [
            ("map_yandang.jpg", "《雁宕图》：清康熙刻本《五岳游草》原刊版画，绘温州雁荡山灵峰、灵岩、大龙湫与百一奇峰"),
        ],
    },

    # 卷四 · 04 台中山水可游者记 (12 paras: 0..11)
    "vol04_04_taizhong": {
        0: [
            ("map_taizhong.jpg", "《台中图》：清康熙刻本《五岳游草》原刊版画，绘台州府城巾子山、大固山、东湖与灵江海门"),
        ],
        1: [
            ("boer_linhai_02_jinzishan_pan.jpg", "浙江台州府城（临海）巾子山全景，可见山顶东西双塔与山腰中塔（1906–1909年，柏石曼摄，载1931年《中国的建筑与宗教文化·宝塔》）"),
            ("boer_linhai_01_east_pagoda.jpg", "临海巾子山东峰大文峰塔近景旧影（1906–1909年，柏石曼摄）"),
        ],
        2: [
            ("tz_03_jinfengta_shina.jpg", "浙江台州临海巾子山巾峰塔旧影（1920年代，《支那文化史蹟》）"),
            ("boer_linhai_03_qianfota.jpg", "临海巾子山麓龙兴寺千佛塔与府城民居旧影（1906–1909年，柏石曼摄）"),
        ],
        3: [
            ("tz_02_qianfota_shina.jpg", "浙江台州临海龙兴寺千佛塔旧影（1920年代，《支那文化史蹟》）"),
        ],
        8: [
            ("tz_01_baibuxi_ziyang.jpg", "浙江台州百步岭紫阳道院旧影（1920年代，《支那文化史蹟》）"),
        ],
    },
}

# Strict editorial invariant: no single paragraph anywhere may stack > 2 figures!
for _cid, _fmap in UPPER_FIGURES.items():
    for _pidx, _figs in _fmap.items():
        assert len(_figs) <= 2, f"Clustered figures (>2) in {_cid}[{_pidx}]: {len(_figs)}"
