eval_set=[
    #=======单文档事实（6题）=========
    {
        "question":"年假有几天？",#要问的问题
        "expected_keywords":["5天","10天","15天"],#答案里必须出现的关键词（用来判断答对没）
        "expected_source":"03_休假与年假制度.pdf"#期望命中的PDF文件名（放幻觉题填None）
    },
    {
        "question":"迟到多久按旷工一天处理？",
        "expected_keywords":["2小时"],
        "expected_source":"02_考勤管理办法.pdf"
    },
    {
        "question":"出差住宿费一线城市每晚不超过多少？",
        "expected_keywords":["500"],
        "expected_source":"04_费用报销与差旅制度.pdf"
    },
    {
        "question":"婚假几天？",
        "expected_keywords":["3天"],
        "expected_source":"03_休假与年假制度.pdf"
    },
    {
        "question":"发现数据泄密需要在多久内报告？",
        "expected_keywords":["1小时"],
        "expected_source":"06_信息安全与保密制度.pdf"
    },

    #========复合问题（2题）===========
    {
        "question":"年假有几天？请假需要提前几天？报销超过30天还能报销吗？",
        "expected_keywords":["5天","10天","15天","3个工作日","不能","拒绝"],
        "expected_source":"04_费用报销与差旅制度.pdf"
    },
    {
        "question":"入职满三年有几天年假？年假要提前几天申请？",
        "expected_keywords":["10天","3个工作日"],
        "expected_source":"03_休假与年假制度.pdf"
    },

    #==========跨文档（2题）===============
    {
        "question":"请假流程在哪个制度里？请假需要提前在哪个系统提交？",
        "expected_keywords":["OA","休假与年假制度"],
        "expected_source":"03_休假与年假制度.pdf"
    },
    {
        "question":"加班可以选调休吗？调休要在多久内用完？",
        "expected_keywords":["调休","3个月"],
        "expected_source":"02_考勤管理办法.pdf"
    },

    #=========防幻觉（2题）==========
    {
        "question":"公司股票代码是多少？",
        "expected_keywords":["不知道","未提及"],
        "expected_source":None
    },
    {
        "question":"公司CEO是谁？",
        "expected_keywords":["不知道","未提及"],
        "expected_source":None
    },

        # ===== 新增：边界、模糊问法、跨文档、防幻觉（9题） =====
    {
        "question": "迟到刚好30分钟算旷工吗？",
        "expected_keywords": ["旷工半天"],
        "expected_source": "02_考勤管理办法.pdf"
    },
    {
        "question": "请假3天需要谁审批？",
        "expected_keywords": ["直属经理", "抄送人力资源部"],
        "expected_source": "03_休假与年假制度.pdf"
    },
    {
        "question": "报销刚好30天还能报吗？",
        "expected_keywords": ["30天", "可以"],
        "expected_source": "04_费用报销与差旅制度.pdf"
    },
    {
        "question": "请个假找谁批啊？",
        "expected_keywords": ["OA", "提交申请"],
        "expected_source": "03_休假与年假制度.pdf"
    },
    {
        "question": "出差能住多少钱的酒店？",
        "expected_keywords": ["500", "350"],
        "expected_source": "04_费用报销与差旅制度.pdf"
    },
    {
        "question": "加班工资怎么算？",
        "expected_keywords": ["1.5倍", "2倍", "3倍"],
        "expected_source": "02_考勤管理办法.pdf"
    },
    {
        "question": "离职时年假没休完怎么办？",
        "expected_keywords": ["折算工资"],
        "expected_source": "03_休假与年假制度.pdf"
    },
    {
        "question": "公司地址在哪里？",
        "expected_keywords": ["不知道", "未提及"],
        "expected_source": None
    },
    {
        "question": "公司注册资本是多少？",
        "expected_keywords": ["不知道", "未提及"],
        "expected_source": None
    },
]