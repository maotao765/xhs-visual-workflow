<h1 align="center">XHS Visual Workflow</h1>
<p align="center"><strong>小红书图文创作助手</strong> · by maotao</p>
<p align="center">给一个小红书号，拆解高赞笔记，写出自己的选题，再把它做成图文。</p>
<p align="center"><a href="QUICKSTART.md">新手上手</a>　·　<a href="references/titles.md">标题怎么写</a>　·　<a href="SKILL.md">完整工作流</a>　·　<a href="LICENSE">免费非商业使用</a></p>

## 图文作品展示

| 气色蜡黄，先调这 4 个习惯 | 熬夜党饮食红黑榜 |
|:---:|:---:|
| [![习惯篇封面](docs/examples/habits-1.jpg)](docs/examples/habits-1.jpg) | [![饮食篇封面](docs/examples/food-1.jpg)](docs/examples/food-1.jpg) |

同一个插画角色，两种内页排法。点击任意图片可查看大图。以下作品仅展示图文设计，图中健康说法未经医学审核。

### 01　气色蜡黄，先调这 4 个习惯

每页用一种颜色标记一个习惯。横向分栏把人物动作和短句放在一起，最后一页用插画小条目收尾。

| 习惯一 · 吃对温热食物 | 习惯二 · 睡够养好血 |
|:---:|:---:|
| [![习惯一 · 吃对温热食物](docs/examples/habits-2.jpg)](docs/examples/habits-2.jpg) | [![习惯二 · 睡够养好血](docs/examples/habits-3.jpg)](docs/examples/habits-3.jpg) |

| 习惯三 · 暖身不耗气 | 习惯四 · 减少额外消耗 |
|:---:|:---:|
| [![习惯三 · 暖身不耗气](docs/examples/habits-4.jpg)](docs/examples/habits-4.jpg) | [![习惯四 · 减少额外消耗](docs/examples/habits-5.jpg)](docs/examples/habits-5.jpg) |

### 02　熬夜党饮食红黑榜

每页四格，食物插画占据画面中心。前两页用彩色底图区分类别，后两页用人物表情和叉号突出对比。

| 红榜 · 蛋白和蔬菜 | 红榜 · 补水和好油 |
|:---:|:---:|
| [![红榜 · 蛋白和蔬菜](docs/examples/food-2.jpg)](docs/examples/food-2.jpg) | [![红榜 · 补水和好油](docs/examples/food-3.jpg)](docs/examples/food-3.jpg) |

| 黑榜 · 尽量少碰 | 黑榜 · 熬夜夜宵别乱补 |
|:---:|:---:|
| [![黑榜 · 尽量少碰](docs/examples/food-4.jpg)](docs/examples/food-4.jpg) | [![黑榜 · 熬夜夜宵别乱补](docs/examples/food-5.jpg)](docs/examples/food-5.jpg) |

## 安装

[直接下载安装包 xhs-visual-workflow.zip](https://github.com/maotao765/xhs-visual-workflow/raw/HEAD/xhs-visual-workflow.zip)，在支持 Agent Skills 的客户端导入。XHS Visual Workflow 是展示名，安装后搜索 `xhs-visual-workflow`。没有 Release 时，可通过 **Code → Download ZIP** 下载源码，将解压后的项目根目录改名为 `xhs-visual-workflow`，再导入文件夹。

第一次使用可先试 [免登录的示例指令](QUICKSTART.md)。技能本身免费，浏览器与生图能力由客户端提供，相关服务可能收费。

## 用四句话完成一篇笔记

选中技能，将第一句中的账号换成你要分析的小红书号。

| 发送 | 你会看到 |
|---|---|
| 分析博主〈小红书号〉 | 主页可核实的高赞图文、逐页依据和八维创作风格档案 |
| 给我10个选题 | 原题与新题对照、复刻等级、具体大纲 |
| 选03，写稿并出样 | 逐页文案、封面和一张代表内页 |
| 按样稿做整套 | 全套图片与交付检查 |

只发账号时默认接着做选题。想先看文字可以说「选03，先写文案」。已有稿件可直接说「用这份稿子出样」。

## 如何筛选与创作

- 按主页点赞排序。排除视频，按笔记 ID 去重，同赞保留主页顺序。缩写按显示值折算，访问范围有限时披露缺项。
- 对入榜笔记逐页区分画面信息和文字信息。按受众、选题、标题、结构、文字、图文分工、视觉、跨篇规律建立档案。
- [标题规则](references/titles.md) 先判断新需求是否成立，再依次尝试保留句式、延伸相邻需求、沿用心理动机。最后单看封面检查题意。
- [出图规则](references/image-production.md) 默认竖版 3:4，分开交付画面提示与上图文字。整套完成后仅按清单清理此次临时参考副本。

## 运行条件和隐私

本项目提供 Agent 指令和可选 Python 排序脚本。在线分析需要宿主提供可交互浏览器及读图能力，登录和安全验证由用户在官方窗口完成。请遵守平台规则与访问限制。浏览器不可用时，技能会报告阻塞点。没有出图工具时交付分镜与提示词。不同客户端的执行结果可能不同。

保持项目素材与技能目录分离。提交问题时请隐去账号、原图、私有链接和登录信息。本项目与小红书无官方关联。使用者需自行确认素材、模型输出及发布渠道的使用权限。

## 验证排序脚本

在仓库根目录运行 `python3 -m unittest discover -s tests -v`。测试只使用虚构数据，无需网络或登录。脚本的输入格式见 [SKILL.md](SKILL.md)。


## 分享和修改

可以非商业自用、修改、分享原仓库链接，亦可按 GitHub 条款在站内 fork。未经许可请勿把原版或改版重新打包对外分发。完整边界见 [LICENSE](LICENSE)。请勿在反馈中上传真实登录信息或他人隐私。
