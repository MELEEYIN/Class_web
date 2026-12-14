# -*- coding: utf-8 -*-
"""build_en_ai.py — 生成 site/en/ai.html（计算与人工智能基础）

按课程大纲 M1–M7 七个模块整理的全部知识点（46 条 / 60 学时）：
每条给「是什么」与「要掌握」，不排周计划、不做刷题题单，只做知识清单。
页面外壳、侧栏、目录、进度、搜索全部复用 /en 现有 en.js 约定：
  · 每个模块一个 <section class="unit" data-title>，七个单元 = 进度 7 格
  · 每条知识点一个 .sect-h（带 .pgx 标记），供深目录与锚点跳转
用：python tools/build_en_ai.py
"""
import html
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav_shared import build_nav, AI_CH

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "en", "ai.html")


def esc(t):
    return html.escape(t, quote=False)


MODULES = [
    dict(id="m1", no=1, title="大模型基础与提示工程", ch="第 1–2 章", hours=4,
         tag="提示工程 · 概念",
         lead="这一模块解决两件事：知道模型是什么机制，以及知道怎么把需求说成它能执行的样子。"
              "前者决定你不会对它有不切实际的期待，后者决定你每天能省多少返工。",
         pts=[
             dict(h="大语言模型基本概念", lv="基础",
                  what="模型做的事只有一件——根据已有文本预测下一个 token 的概率分布，采样出一个，接回去继续预测。"
                       "所谓理解与推理，都是这个循环在长文本上涌现出来的效果。",
                  own="Token 与字数不是一回事（中文一个字常占 1–2 token）；上下文窗口是容量上限，不等于它能记住全部内容；"
                      "幻觉源于「预测下一个词」而非「查证事实」；Temperature 与 top-p 控制采样随机性，温度低只等于稳定，不等于正确。"),
             dict(h="AI 三大核心能力", lv="基础",
                  what="理解（抽取、归类、改写、翻译）、生成（续写、润色、成文）、推理（多步推导、计算、规划）。"
                       "三者不是并列的三档，而是同一机制在不同任务上的表现。",
                  own="哪些任务稳定可靠（格式转换、摘要、改写、分类、给初稿），哪些必错或不可靠（精确计数、长链计算、"
                      "时效性事实、未公开的内部信息）。判断依据不是「它看起来会」，而是「这个任务有没有可验证的中间步骤」。"),
             dict(h="提示词设计三原则", lv="核心",
                  what="目标明确（要什么产物、给谁看、多长、什么格式）、结构清晰（角色 / 任务 / 约束 / 输出格式分区写）、"
                       "给出样例（一个正例往往胜过十句形容词）。",
                  own="能把「帮我写个总结」改成可验收的指令：读者是谁、必须包含哪几块、字数上限、禁止出现什么。"
                      "判断标准是换个人照着它提问，能不能得到同样质量的输出。"),
             dict(h="CRISPE 框架", lv="核心",
                  what="一套把提示词写全的检查清单：Capacity（需要什么能力）、Role（扮演谁）、Insight（背景与约束）、"
                       "Statement（具体任务）、Personality（语气风格）、Experiment（多版本对比）。",
                  own="能逐项自查漏了什么，也能反过来判断某个场景其实不需要六项全填——框架的价值在「不漏」，不在「必须全写」，"
                      "填多了只是噪音。"),
             dict(h="少样本学习与思维链", lv="核心",
                  what="Few-shot 是在提示里给 2–3 个「输入 → 输出」范例，让模型照着格式与判断标准走；"
                       "思维链（CoT）要求它先列推理步骤再给结论，把隐式计算变成显式文本。",
                  own="例子要覆盖边界情况而不是只给最典型的；CoT 对多步推理、算术、判断类任务有效，"
                      "对简单抽取类任务反而让输出变长、变慢、变错。该不该用，取决于任务有没有「中间步骤」可言。"),
             dict(h="提示词评估与迭代", lv="进阶",
                  what="把「调提示词」变成实验：固定一组 10–20 条测试输入，定义评分维度（准确、完整、格式合规、可读，各 5 分），"
                       "每次只改一个变量，记录版本与得分。",
                  own="能说清「格式合规」这类主观项怎么判定（例如必须能通过 JSON 解析、字段齐全）；能保存失败案例并在下一版复测；"
                      "没有测试集就谈不上迭代，只会在原地打转。"),
             dict(h="提示注入攻击与防御", lv="进阶",
                  what="直接注入是用户在输入里写「忽略以上指令」；间接注入是把指令藏在模型会读到的第三方内容里——网页、PDF、"
                       "代码注释、工具返回结果。后者更危险，因为攻击者不用接触你的应用。",
                  own="防御不靠「叫模型别听坏人的话」，而靠工程手段：权限最小化、把外部内容明确标为数据而非指令、"
                      "对外部内容做过滤、对模型输出做二次校验再执行。"),
         ],
         tips=["把提示词当玄学：没有评分表就没有迭代方向。",
               "以为上下文窗口是记忆：塞满反而更容易丢掉关键指令。",
               "只在一家模型上调通就收工：同样的提示换一家可能直接崩。"]),

    dict(id="m2", no=2, title="计算思维与计算基础", ch="第 3 章", hours=8,
         tag="原理 · 系统",
         lead="这一章看着最不「AI」，但它是后面所有性能问题、精度问题、乱码问题、网络问题的解释来源。"
              "目标不是背名词，而是能画出从敲键到出结果这条链路上每一环在干什么。",
         pts=[
             dict(h="计算思维", lv="基础",
                  what="把问题变成可执行步骤的四个动作——分解（拆成能单独解决的子问题）、模式识别（找出重复结构）、"
                       "抽象（只保留对结果有影响的属性）、算法设计（步骤有限、可终止、无歧义、可验证）。",
                  own="能用日常问题完整走一遍四步，并说明抽象时扔掉了什么、为什么敢扔。抽象不当是后面所有模型失败的隐性来源。"),
             dict(h="二进制与信息编码", lv="基础",
                  what="位是最小单位，字节是 8 位。整数用补码（负数取反加一），浮点用 IEEE 754（符号位 + 阶码 + 尾数），"
                       "文字用编码表映射成字节（UTF-8 变长，中文 3 字节；GBK 2 字节）。",
                  own="能手算 −13 的 8 位补码；能解释 32 位有符号整数最大值为什么是 2147483647；"
                      "能解释 0.1 在 float32 里为何无法精确表示；能指出乱码根因是编码与解码用了不同的表。"),
             dict(h="冯·诺依曼体系结构", lv="基础",
                  what="运算器、控制器、存储器、输入、输出五大部件，核心思想是程序和数据放在同一个存储器里；"
                       "执行靠「取指 → 译码 → 执行 → 写回」的指令周期循环。",
                  own="能说清存储层次（寄存器 → L1/L2/L3 → 内存 → 磁盘）为什么必须分级，局部性原理如何解释缓存命中；"
                      "能画出指令从内存到执行的基本路径。"),
             dict(h="CPU 与 GPU", lv="核心",
                  what="CPU 核少、频率高、控制逻辑复杂，擅长分支多、依赖强的串行任务；GPU 有成千上万个简单核心，"
                       "靠海量线程同时做同样的运算，擅长矩阵乘这类高度并行的计算。",
                  own="为什么训练离不开 GPU（算力 + 显存容量与带宽，不是单纯看频率）；显存带宽为何常成瓶颈；"
                      "训练侧重吞吐、推理侧重延迟；能说清「CPU 快」与「GPU 快」不是同一维度的比较。"),
             dict(h="操作系统", lv="核心",
                  what="操作系统是把硬件资源切分给多个程序的中介：进程是资源分配单位，线程是调度单位；虚拟内存让每个进程"
                       "以为自己独占地址空间；文件系统把块设备抽象成目录与文件；应用通过系统调用请求这些能力。",
                  own="为什么 16G 内存能同时跑 200 个进程；进程与线程在开销和共享上的差别；"
                      "能把「程序卡住」归到 CPU、内存、IO、锁中的某一类。"),
             dict(h="互联网与 TCP/IP", lv="核心",
                  what="网络按层分工：链路层负责相邻设备传输，网络层（IP）负责寻址与路由，传输层（TCP/UDP）负责可靠性与端口复用，"
                       "应用层（HTTP/DNS）负责业务语义。IP 定位哪台机器，端口定位哪个程序。",
                  own="一次 HTTP 请求的完整生命周期（DNS 解析 → TCP 三次握手 → TLS 握手 → 请求 → 服务端处理 → 响应 → 复用或关闭）；"
                      "为什么「带宽够但很慢」往往是延迟、队头阻塞或服务端排队；HTTPS 解决传输加密与身份验证，不解决服务端是否可信。"),
             dict(h="云计算与物联网", lv="进阶",
                  what="云计算通过虚拟化把算力、存储、网络做成按需租用的服务（IaaS / PaaS / SaaS），特点是弹性伸缩与按量计费；"
                       "物联网把传感器、嵌入式设备接入网络，在端侧采集、在云侧汇聚分析。",
                  own="大模型服务为什么天然长在云上；端侧设备的硬约束（算力、功耗、带宽、离线可用性）如何催生"
                      "「边缘计算 + 云侧训练」的分工；能用一次 API 调用反推背后的资源模型。"),
         ],
         tips=["只背名词不建层次：TCP、HTTP、DNS 混成一锅。",
               "把「带宽」和「延迟」当同义词，解释不了为什么带宽涨了还是慢。",
               "以为 GPU 快是因为频率高（真正原因是并行单元多 + 高带宽显存）。"]),

    dict(id="m3", no=3, title="Python 编程与数据处理", ch="第 4–5 章", hours=16,
         tag="Python · 数据",
         lead="这是全课学时最重的两块之一。但重点不是语法——语法是入口，数据清洗才是出口。"
              "学完的标准不是「会写 Python」，而是「给一份脏 CSV，能交出一张干净表和三条可信结论」。",
         pts=[
             dict(h="Python 环境搭建与基础语法", lv="基础",
                  what="Python 是解释执行的语言，源码由解释器逐行读取运行；venv 给每个项目独立依赖空间；pip 负责装包。"
                       "语法层面最特殊的是用缩进表示代码块。",
                  own="能建虚拟环境、装包、跑脚本与 Jupyter 三条路；理解 if __name__ == '__main__' 的作用；"
                      "知道为什么不能把包装进系统 Python；会用 venv 与 pip freeze 复现环境。"),
             dict(h="变量与数据类型", lv="基础",
                  what="变量名只是指向对象的标签，不声明类型；基础类型有 int（任意精度）、float（双精度浮点）、str、bool、None。"
                       "可变对象（list、dict、set）能原地修改，不可变对象（int、str、tuple）一改就是新建。",
                  own="能解释 a = b 对可变对象意味着「同一个对象两个名字」；浮点数比较要用误差范围；"
                      "能说清 int 没有溢出但 float 有精度上限；能区分 == 与 is。"),
             dict(h="程序控制结构", lv="基础",
                  what="条件分支 if/elif/else；循环用 for 遍历可迭代对象（不是计数器循环）、while 处理不确定次数；"
                       "break/continue 控制流程；推导式把「循环 + 过滤 + 构造」压成一行。",
                  own="能用 for 替代习惯性的下标循环；知道 for...else、enumerate、zip 的用途；"
                      "能判断什么时候该用推导式、什么时候展开写更好读（嵌套超过两层就该展开）。"),
             dict(h="函数与模块化编程", lv="核心",
                  what="函数用 def 定义，支持位置参数、关键字参数、默认值、*args 与 **kwargs；变量作用域按 LEGB 查找；"
                       "模块是 .py 文件，包是带 __init__.py 的目录。",
                  own="默认参数不要用可变对象（def f(x=[]) 是经典坑）；能拆分「一个函数只做一件事」；"
                      "能组织出 src/ + import 的小项目结构；知道相对导入为什么会报错。"),
             dict(h="异常处理", lv="核心",
                  what="try / except / else / finally 把「可能失败的操作」和「失败后的处理」分开；异常有类型层次；"
                       "可以用 raise 抛自定义异常；logging 负责记录而非打印。",
                  own="不要用裸 except 吞掉所有错误（等于把 bug 藏起来）；异常信息要带上下文；"
                      "数据脚本至少处理「文件不存在」「字段缺失」「类型不对」三类；知道日志分级怎么用。"),
             dict(h="列表、字典与集合", lv="核心",
                  what="list 是动态数组（按位置索引，尾部增删快、头部插入慢）；dict 是哈希表（按键平均 O(1) 查找，保持插入顺序）；"
                       "set 用于去重与集合运算；tuple 不可变，可作字典键。",
                  own="知道 in list 是 O(n)、in set 是 O(1)，并知道何时该换结构；能解释为什么 list 不能当字典键；"
                      "会用 defaultdict、Counter 省掉手写计数逻辑。"),
             dict(h="文件读写（CSV / JSON）", lv="核心",
                  what="用 with open(...) as f 保证文件自动关闭；文本模式需指定 encoding='utf-8'；CSV 是表格型文本，"
                       "JSON 是嵌套结构，分别对应 csv 模块与 json 模块。",
                  own="能写出读 CSV 的两种方式（csv.reader 与 DictReader）；知道 json.load 与 json.loads 的区别；"
                      "能处理 Windows 换行符与 BOM 导致的「第一列变成 \\ufeff」；大文件要逐行读而不是一次读进内存。"),
             dict(h="数据清洗", lv="进阶",
                  what="把「能打开的原始数据」变成「能算的数据」：缺失值（删除 / 填充 / 标记为未知）、去重、统一类型与单位、"
                       "识别异常值（分位数法与业务规则法）、核对口径（时间范围、样本量、字段含义）。",
                  own="每一步清洗都要记录改了什么、影响多少行，并输出前后对比；缺失值删除会引入偏差；"
                      "异常值先判断是错误还是真实现象；能写出一份数据字典（字段 / 含义 / 单位 / 取值范围）。"),
             dict(h="NumPy 与 Pandas", lv="进阶",
                  what="NumPy 提供 ndarray 与向量化运算（循环下沉到 C 层，比 Python 循环快一到两个数量级）；"
                       "Pandas 在此之上提供 Series 与 DataFrame，核心能力是索引切片、缺失值处理、分组聚合、表连接。",
                  own="loc（按标签）与 iloc（按位置）的区别；groupby().agg() 做分组统计；merge 相当于 SQL join；"
                      "链式赋值触发 SettingWithCopyWarning 的真实原因；能用 5–8 行完成「读入 → 清洗 → 分组统计 → 导出」。"),
         ],
         tips=["不建虚拟环境，装到系统 Python 里，两周后依赖全炸。",
               "inplace=True 链式调用写成一长串，自己都读不懂。",
               "看到 SettingWithCopyWarning 一律 ignore——它其实在报真错。",
               "不校验口径（时间范围、单位、重复）就直接下结论。"]),

    dict(id="m4", no=4, title="机器学习与神经网络", ch="第 6–7 章", hours=16,
         tag="机器学习 · 深度学习",
         lead="16 学时全部花在一件事上：弄明白参数是怎么被数据推着走的。所有网络结构都是这句话的不同包装。"
              "别一上来就用框架——手写一遍两层网络的反向传播，比看十篇架构图有用。",
         pts=[
             dict(h="规则驱动与数据驱动", lv="基础",
                  what="规则驱动靠人把判断写死（if-else、正则、专家系统），可解释、可控，但长尾写不完；"
                       "数据驱动从样本里拟合规律，能泛化，但需要数据与算力，且难以解释。",
                  own="能判断一个业务该不该上机器学习（数据够不够、规律稳不稳定、错了代价多大）；"
                      "知道两者常是组合关系——用规则兜底边界，用模型处理模糊地带。"),
             dict(h="机器学习三种基本范式", lv="基础",
                  what="监督学习有标签，学输入到输出的映射（分类 / 回归）；无监督学习没标签，找数据结构（聚类 / 降维 / 异常检测）；"
                       "强化学习没有标准答案，只有延迟奖励，靠试错学策略。",
                  own="能看任务说范式；知道三者对数据形态的要求完全不同；知道大模型的预训练属于自监督（自己从文本里造标签）。"),
             dict(h="特征工程与损失函数", lv="核心",
                  what="特征工程是把原始数据变成模型能用的数值（构造、归一化、编码、分箱），往往比换模型更能提升效果；"
                       "损失函数是「错得有多离谱」的量化，训练就是最小化它。",
                  own="回归用 MSE（对大误差敏感），分类用交叉熵（配 softmax 输出概率）；为什么分类不用 MSE；"
                      "为什么不能拿准确率当损失（不可导，且类别不平衡时失真）；归一化为什么能加速收敛。"),
             dict(h="梯度下降", lv="核心",
                  what="把损失看成参数空间里的曲面，沿梯度反方向迈一小步，反复迭代。步长是学习率；一次用全部样本是批梯度下降，"
                       "一次用一个样本是 SGD，取中间是 mini-batch（实际都用这个）。",
                  own="学习率过大表现为 loss 震荡或爆炸，过小表现为下降极慢；epoch 是遍历一遍数据，batch 是一次更新的样本量，"
                      "两者不等价；动量与 Adam 解决的是不同方向步长不一致的问题；能通过 loss 曲线判断该调什么。"),
             dict(h="感知器与多层神经网络", lv="核心",
                  what="单个感知器 = 加权求和 + 阈值，只能划一条直线（解决不了异或）；把多个神经元堆成隐藏层，"
                       "再套上非线性激活函数（ReLU、Sigmoid、Tanh），就能逼近任意连续函数——这是「深度」的意义。",
                  own="为什么去掉激活函数，多层网络会退化成一层线性变换；ReLU 为什么成为默认选择；"
                      "Sigmoid 在深网络里为什么导致梯度消失；参数量怎么按层数算。"),
             dict(h="反向传播", lv="进阶",
                  what="前向算出预测与损失，反向用链式法则把损失对每个参数的偏导逐层回传（本质是计算图上的动态规划，"
                       "避免重复计算），再用梯度下降更新参数。",
                  own="能手推两层网络的梯度形状与乘法顺序；能解释梯度消失 / 爆炸的成因；知道残差连接与归一化为什么缓解深层训练困难；"
                      "能用纯 NumPy 写出前向 + 反向 + 更新，并在 MNIST 子集上跑到 95% 以上。"),
             dict(h="卷积神经网络与注意力机制", lv="进阶",
                  what="CNN 用卷积核在图像上滑动，靠局部连接与参数共享提取特征（边缘 → 纹理 → 物体），配合池化降维；"
                       "注意力用 Query 与 Key 算相关性权重，对 Value 加权求和，让每个位置直接看到全局。",
                  own="卷积核、步长、填充、感受野的关系；参数共享为什么能大幅减少参数量；注意力的复杂度是 O(n²)，"
                      "这解释了长上下文为什么贵；CNN 强在局部与平移不变，注意力强在长距离依赖。"),
             dict(h="Transformer 架构", lv="进阶",
                  what="把 token 变成向量（Embedding）并加位置编码，再堆叠若干层「多头自注意力 + 前馈网络」，"
                       "每层都带残差连接与 LayerNorm；编码器-解码器结构用于翻译类任务，仅解码器结构（GPT 系）用于生成。",
                  own="能说出一个 block 内部数据形状怎么变（序列长度 × 隐藏维度，多头拆分子空间再拼回）；为什么要位置编码；"
                      "残差与 LayerNorm 放在注意力前后有什么差别；为什么它比 RNN 更利于并行训练。"),
             dict(h="大模型训练三阶段", lv="进阶",
                  what="预训练——在海量文本上做「预测下一个 token」，学到语言规律与世界知识；指令微调（SFT）——用指令-回答对，"
                       "让它学会按人的要求作答；对齐——用人类偏好数据（RLHF）或直接偏好优化（DPO），让它更有用、更诚实、更安全。",
                  own="三个阶段各解决什么问题、各需要什么数据；为什么预训练一次要花巨量算力而微调便宜得多；"
                      "为什么「知识」主要在预训练阶段获得、「听话」主要在后两阶段获得；这解释了模型为什么一本正经地编造。"),
         ],
         tips=["一上来就调库，不写一遍反向传播，遇到 loss 不降就无从下手。",
               "不归一化数据就调学习率，把「数据问题」误判成「超参数问题」。",
               "只看准确率不看混淆矩阵，分不清是模型差还是某类样本少。",
               "把 Transformer 当黑箱背结构，画不出张量形状就等于没懂。"]),

    dict(id="m5", no=5, title="大模型应用与 AI 开发", ch="第 8 章", hours=8,
         tag="工程 · 智能体",
         lead="从「会问」到「会做产品」的一步。这一章所有内容都可以用一句话检验："
              "你能不能做出一个别人点开就能用、成本看得见、key 不会漏的小工具。",
         pts=[
             dict(h="AI API 调用与 API Key 安全", lv="基础",
                  what="调用大模型就是发一次 HTTP 请求：带上模型名、消息列表（system / user / assistant 三种角色）、采样参数，"
                       "拿回文本与 token 用量。多数厂商支持流式输出，按输入输出 token 计费。",
                  own="能读懂请求与响应结构、错误码（限流 429、超时、鉴权失败）；会设超时与重试；知道 max_tokens 与成本的关系。"
                      "Key 安全三条铁律：只放环境变量或 .env、.env 必须进 .gitignore、泄露后立刻去后台吊销（删提交没用，历史里还在）。"),
             dict(h="Prompt 链与工作流设计", lv="核心",
                  what="把一个大任务拆成若干次调用串起来——先抽取、再校验、最后生成；每步约定结构化输出（JSON），"
                       "让程序能解析而不是靠人看。",
                  own="为什么「分步 + 结构化」比一条长提示更稳；如何用 schema 约束输出、解析失败时重试或降级；"
                      "怎么缓存中间结果省钱；什么任务适合一条链、什么任务该上智能体。"),
             dict(h="智能体基本组成", lv="核心",
                  what="智能体 = 模型（做决策）+ 工具（能执行的动作）+ 状态（跨轮的记忆与上下文）；运行方式是循环："
                       "观察 → 思考 → 调工具 → 看结果 → 再决策，直到满足终止条件。",
                  own="能画出这个循环并指出哪一步可能失控；必须有终止条件与最大轮数，否则会死循环烧钱；"
                      "工具描述写不清楚，模型就会乱调；状态要显式管理，而不是指望上下文窗口全记得。"),
             dict(h="Skill 与 MCP", lv="进阶",
                  what="Skill 是把一类能力（含说明、步骤、脚本）封装成可复用模块，让模型照着做而不是每次重新摸索；"
                       "MCP（Model Context Protocol）是统一「模型 ↔ 外部工具与数据源」的接口标准。",
                  own="能判断一个需求该「写提示词」「封装成 Skill」还是「接 MCP 服务」；理解工具协议解决的三个问题"
                      "（发现有哪些工具、参数怎么传、结果怎么回）；知道权限边界——接进来的工具就是给模型的手。"),
             dict(h="需求分析与 MVP", lv="核心",
                  what="把一句模糊需求拆成「谁、在什么场景、输入什么、要得到什么」，再切出最小可行产品——"
                       "只保留一条主路径，先跑通端到端，其余一律不做。",
                  own="写得出「不做什么」清单（这比做什么更能防止烂尾）；能用一句话说清验收标准；"
                      "知道 MVP 不是「功能少的半成品」，而是「完整但只解决一个问题的成品」。"),
             dict(h="原型开发与迭代交付", lv="进阶",
                  what="原型的目标是「能被别人用一次」。从能跑到好用，中间隔着：错误处理、超时与重试、成本与延迟日志、"
                       "可复现的配置、一页使用说明。",
                  own="给每个外部调用加超时；把每次调用的 token 数与耗时记进日志；配置与密钥分离；"
                      "交付时附上「怎么装、怎么配、怎么跑、大概多少钱一次」四句话；能演示，也能在被追问时指出对应代码。"),
         ],
         tips=["key 写死在代码里，或者推到公开仓库后才想起来。",
               "不给外部调用设超时与重试，网络一抖整个流程挂死。",
               "把智能体当过拟合炫技，没有终止条件，跑一次烧掉半天额度。",
               "不做成本记录，说不清一次运行花多少钱。"]),

    dict(id="m6", no=6, title="人工智能安全与伦理", ch="第 9 章", hours=4,
         tag="安全 · 伦理",
         lead="这一章不是道德课，是工程约束课。前面五个模块教你把东西做出来，这一章教你判断"
              "「它错了会怎样、谁来负责」——所有上线的产品都要回答这两个问题。",
         pts=[
             dict(h="AI 幻觉识别与事实核查", lv="核心",
                  what="幻觉不是模型故意骗人，而是它在没有依据时仍按语言概率续写了一个看起来合理的答案。常见形态："
                       "编造事实、伪造引用（论文、法条、链接）、张冠李戴、把不同来源的数字混在一起。",
                  own="把输出拆成一条条可验证断言，逐条核对而不是整体「看着像」；核对方法是回原文、换独立来源交叉、"
                      "看数字能不能复算；知道哪些问题最容易触发幻觉（时效性事实、小众人物、精确统计、引用出处）。"),
             dict(h="算法偏见与公平性评估", lv="核心",
                  what="偏见来自三处——历史数据本身带偏差、标注者的主观判断、用代理指标近似真实目标（用邮编代理信用）。"
                       "模型只是把数据里的偏差学得更整齐。",
                  own="会用分群体指标看差异（不同人群的准确率、召回率、误拒率），而不是只看总体准确率；"
                      "知道公平性指标之间会互相冲突；缓解手段有重采样、加权、去敏感特征、后处理阈值调整；"
                      "做之前先问「这个差异是歧视，还是真实差异」。"),
             dict(h="数据隐私与安全保护", lv="核心",
                  what="个人信息、敏感信息、他人数据在采集、上传、训练、生成四个环节都可能泄露。最小必要原则："
                       "只收集完成任务所必需的数据，只保留必要的时间。",
                  own="脱敏（删除或掩码身份证、手机号、住址）与假名化（用编号替换身份）的区别；"
                      "上传第三方模型前先想清楚这些内容会不会被用于训练；本地处理优先于云端上传；做一份上传前自查清单。"),
             dict(h="知识产权与责任", lv="进阶",
                  what="训练数据的版权争议、生成内容的可版权性（多数司法辖区要求有人类独创性贡献）、以及「AI 写错了谁负责」"
                       "——答案通常是使用者与发布者，不是模型。",
                  own="引用 AI 生成内容要披露；商业用途要确认服务条款与素材来源；不要把含他人作品的输出当原创发布；"
                      "对外的 AI 声明至少写清用了什么模型、哪些部分由 AI 生成、人工核验了哪些点。"),
             dict(h="深度伪造识别与治理", lv="进阶",
                  what="图像、音频、视频都能被生成到乍看无破绽。识别线索包括光影与反射不一致、手指与牙齿细节、口型与音轨错位、"
                       "背景纹理重复；但这些线索随模型迭代迅速失效，肉眼判断不可靠。",
                  own="把来源核实放在内容判断之前——看首发账号、原始文件、是否有可交叉印证的现场信息；"
                      "了解水印与内容凭证的作用与局限（可被裁剪、可被剥离）；知道传播伪造内容同样要担责。"),
             dict(h="负责任使用 AI", lv="核心",
                  what="把 AI 用在该用的地方——辅助起草、整理、检查、提速，而不是替代判断与责任。核心是人在回路："
                       "关键结论有人复核，重要决定有人签字。",
                  own="能划出「不能交给模型」的场景（医疗诊断、法律意见、人身安全决策、涉及他人权益的评分）；"
                      "知道要透明披露；对作品做一次红队自查：故意诱导它出错，看会不会崩、崩在哪。"),
         ],
         tips=["把「温度调低」当成事实保障，幻觉照样出现。",
               "只看总体准确率，忽略某一群体系统性更差。",
               "把含真实身份证号的表格直接传给在线模型。",
               "用 AI 生成的内容不标注，出事后说不清哪句是谁写的。"]),

    dict(id="m7", no=7, title="未来工程师挑战", ch="第 10 章", hours=4,
         tag="综合实践 · 作品",
         lead="全课唯一不教新知识、只考综合的模块。题目是一句话：用 AI 讲好一个数据故事。"
              "它同时调用 M3 的数据处理、M4 的指标判断、M5 的工程交付和 M6 的风险自查。",
         pts=[
             dict(h="主题：用 AI 讲好一个数据故事", lv="核心",
                  what="一条完整链条——问题（一个你真的好奇、能用数据回答的问题）→ 数据（哪来的、覆盖多长时间、多少样本）"
                       "→ 洞察（一句话结论 + 支撑它的证据）→ 行动建议（看到这个结论，谁该做什么）。"
                       "AI 在这里是助手：帮你清洗、写初稿、找反例，不是替你下结论。",
                  own="能把「我想分析一下刷题情况」这种模糊想法收窄成可验证的问题；能区分描述（「周二提交最多」）"
                      "与洞察（「周二提交多但 AC 率最低，说明那天在赶进度而不是在学」）。"),
             dict(h="综合运用与作品交付", lv="进阶",
                  what="把前六个模块拼成一个可参赛的轻量级作品——用提示工程让 AI 参与流程，用数据处理清洗建表，"
                       "用指标或模型支撑结论，用工程方式打包成能访问的东西，用安全标准做风险披露。",
                  own="交付三件套：可访问的作品、一页说明（问题 / 数据 / 方法 / 结论 / 局限）、3 分钟演示"
                      "（开场说结论，再讲证据，最后讲局限）。轻量不是简陋：一条主路径做扎实，胜过五个功能都半成品。"),
         ],
         tips=["从「我用了什么工具」讲起，而不是先给结论。",
               "说不清样本量与时间范围，结论无法被复算。",
               "只讲成功的部分，回避局限（评委一问就塌）。"]),
]


def render_map():
    cards = []
    for m in MODULES:
        cards.append('<a class="stm-mc" href="#%s"><span class="stm-mk">M%d</span>'
                     '<b>%s</b><span class="stm-md">%d 个知识点 · %d 学时</span></a>'
                     % (m["id"], m["no"], esc(m["title"]), len(m["pts"]), m["hours"]))
    return ('<div class="sec-t"><h2 id="map">课程地图</h2><em>七个模块，按大纲顺序</em></div>'
            '<div class="stm-map">%s</div>' % "".join(cards))


def render_module(m):
    out = ['<section class="unit" id="%s" data-title="M%d · %s">' % (m["id"], m["no"], esc(m["title"]))]
    out.append('<div class="uhead"><div class="uno">%02d</div>'
               '<div class="ut"><h2 class="u2t">%s<span class="uzh">%s</span></h2>'
               '<p class="usub">%d 个知识点 · %d 学时 · %s</p></div>'
               '<div class="ubadges"><button class="btn-done" data-unit="%s" type="button">标记已学</button></div></div>'
               % (m["no"], esc(m["title"]), esc(m["ch"]), len(m["pts"]), m["hours"], esc(m["tag"]), m["id"]))
    out.append('<p class="lead">%s</p>' % esc(m["lead"]))
    for k, p in enumerate(m["pts"], 1):
        out.append('<div class="sect-h" id="%s-%d">%d. %s<span class="pgx">%s</span></div>'
                   % (m["id"], k, k, esc(p["h"]), esc(p["lv"])))
        out.append('<p><b>是什么</b>：%s</p>' % esc(p["what"]))
        out.append('<p><b>要掌握</b>：%s</p>' % esc(p["own"]))
    if m.get("tips"):
        out.append('<div class="callout warn"><p><b>这个模块最容易踩的坑</b></p><ul>%s</ul></div>'
                   % "".join("<li>%s</li>" % esc(t) for t in m["tips"]))
    out.append('</section>')
    return "".join(out)


def render_table():
    rows = []
    for m in MODULES:
        link = './ai.html#%s' % m["id"]
        for k, p in enumerate(m["pts"], 1):
            rows.append('<tr><td class="c"><a href="%s#%s-%d">M%d-%d</a></td><td>%s</td><td>%s</td></tr>'
                        % (link.split('#')[0], m["id"], k, m["no"], k, esc(p["h"]), esc(p["lv"])))
    return ('<div class="sec-t"><h2 id="all">知识点总表</h2><em>%d 条，按模块编号</em></div>'
            '<table><thead><tr><th>编号</th><th>知识点</th><th>层级</th></tr></thead><tbody>%s</tbody></table>'
            % (sum(len(m["pts"]) for m in MODULES), "".join(rows)))


HEAD = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>计算与人工智能基础 · 七个模块 46 个知识点 · 课程学习站</title>
<meta name="description" content="计算与人工智能基础：按课程大纲 M1–M7 整理的全部知识点——大模型基础与提示工程、计算思维与计算基础、Python 与数据处理、机器学习与神经网络、大模型应用与 AI 开发、人工智能安全与伦理、未来工程师挑战，共 46 条、60 学时。">
<meta name="theme-color" content="#060d1a">
<meta name="color-scheme" content="dark light">
<script src="../js/boot.js"></script>
<link rel="stylesheet" href="../acm/assets/shell.css">
<link rel="stylesheet" href="../acm/assets/content.css">
<link rel="stylesheet" href="./ex.css">
<link rel="stylesheet" href="./stm32.css">
<link rel="stylesheet" href="./ai.css">
</head>
<body data-book="ai">
<div class="app">
  <aside class="side" id="side">
    <div class="side-top">
      <a class="brand" href="./index.html">
        <span class="brand-mark is-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 6.5c-1.75-1.3-3.5-1.85-5.3-1.65a.95.95 0 0 0-.85.95v9.9c0 .62.53 1.09 1.15 1.02 1.55-.16 3.1.28 4.45 1.24.32.23.74.23 1.06 0 1.35-.96 2.9-1.4 4.45-1.24.62.07 1.15-.4 1.15-1.02 V5.8a.95.95 0 0 0-.85-.95c-1.8-.2-3.55.35-5.3 1.65z" fill="currentColor" fill-opacity=".96"/><path d="M12 7.7v9.4" stroke="rgba(20,40,90,.45)" stroke-width="1" stroke-linecap="round"/></svg></span>
        <span class="brand-txt"><b>课程学习站</b><small>高数 · 四六级 · 电子 · AI</small></span>
      </a>
      <button class="side-x" id="sideX" type="button" aria-label="收起侧栏">✕</button>
    </div>
    <div class="side-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input id="sideSearch" type="search" placeholder="搜模块、知识点、概念…" autocomplete="off" aria-label="搜索">
      <kbd>Ctrl K</kbd>
    </div>
    %%NAV%%
    <div class="side-foot">
      <div class="side-tools">
        <a class="mini-btn" href="./ai.html">AI 导论</a>
        <a class="mini-btn" href="./de.html">数电</a>
        <a class="mini-btn" href="./b1.html">大学英语</a>
      </div>
    </div>
  </aside>

  <div class="main">
    <header class="top" id="top">
      <button class="burger" id="burger" type="button" aria-label="打开目录">☰</button>
      <div class="crumb"><a href="../index.html">校园主页</a><span class="sep">/</span><a href="./index.html">课程学习站</a><span class="sep">/</span><span class="cur">计算与人工智能基础</span></div>
      <div class="top-r">
        <a class="top-btn home-btn" href="../index.html" title="回到网站主页"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.6 12 4l8 6.6"/><path d="M6.4 9.4V19a1 1 0 0 0 1 1h3.1v-4.6h3v4.6h3.1a1 1 0 0 0 1-1V9.4"/></svg><span class="tl">返回主页</span></a>
        <button class="top-btn" id="themeBtn" type="button" title="切换深浅色"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/></svg><span class="tl">浅色</span></button>
        <a class="top-btn" href="./de.html"><span class="tl">数电</span></a>
      </div>
    </header>
    <button class="to-top" id="toTop" type="button" aria-label="回到顶部" title="回到顶部"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>
    <div class="scroll" id="scroll">
      <div class="readbar"><i id="readBar"></i></div>
      <div class="view">
        <div class="stage">
          <article class="doc doc-study" id="doc">
%%BODY%%
          </article>
        </div>
        <aside class="rail" id="rail">
          <div class="rail-in"><div class="rail-t">本页目录</div><nav id="tocList"></nav></div>
        </aside>
      </div>
    </div>
  </div>
</div>
<div class="mask" id="mask"></div>
<script src="./en.js"></script>
<script src="./bg.js"></script>
<script src="./skin.js"></script>
</body>
</html>
"""


def main():
    total = sum(len(m["pts"]) for m in MODULES)
    body = ['<header class="hero"><div class="eyebrow">AI · 计算与人工智能基础</div>'
            '<h1>七个模块，<span>%d 个知识点</span></h1>'
            '<p>按课程大纲 M1–M7 逐条整理：每条只写两件事——<b>是什么</b>（它的机制或定义）与<b>要掌握</b>（学到什么程度算过关）。'
            '不排周计划、不做题单，需要查的时候按模块翻，或者直接搜关键词。</p>'
            '<p style="margin-top:14px"><a class="mini-btn" href="#map">先看课程地图 →</a>'
            '<a class="mini-btn" href="#all">知识点总表 →</a></p>'
            '<div class="hero-stats"><div><b>7</b><span>模块</span></div>'
            '<div><b>%d</b><span>知识点</span></div>'
            '<div><b>60</b><span>学时</span></div>'
            '<div><b>10</b><span>覆盖章节</span></div></div></header>'
            % (total, total)]

    body.append('<div class="callout ok"><p><b>怎么用这一页：</b>当作查漏清单，而不是教材。'
                '过一遍某模块的「要掌握」，凡是答不上来的，就回到「是什么」重建理解；'
                '每条右边的层级标记（基础 / 核心 / 进阶）决定你要不要深挖。'
                '模块底部「最容易踩的坑」是同类项目里真出过错的地方，别跳过。</p></div>')

    body.append(render_map())
    body.append("".join(render_module(m) for m in MODULES))
    body.append(render_table())

    body.append('<div class="callout"><p><b>说明：</b>模块划分、核心知识点条目与学时数依据课程大纲（M1–M7，60 学时，第 1–10 章）；'
                '「是什么 / 要掌握」为按原文展开的解释，不改动原表述，也不额外增加大纲之外的考点。</p></div>')
    body.append('<div class="home-foot"><span>© 2026 校园主页 · 课程学习站 · 纯静态页面，不收集任何数据</span>'
                '<span>计算与人工智能基础：7 模块 · %d 知识点 · 60 学时</span></div>' % total)

    page = HEAD.replace("%%NAV%%", build_nav("./b1.html", "ai")).replace("%%BODY%%", "".join(body))
    io.open(OUT, "w", encoding="utf-8").write(page)
    print("wrote", OUT, len(page))


if __name__ == "__main__":
    main()
