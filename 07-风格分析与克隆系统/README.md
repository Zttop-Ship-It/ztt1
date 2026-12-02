# 风格分析与克隆系统 1.0

## 在 ztt1 中使用

[启动规则](SYSTEM.md) · [九步操作](逐步操作.md) · [01 至 06 模块交接](仓库协作.md) · [信息图交接模板](templates/infographic.handoff.md) · [示例](examples/infographic/README.md)

从仓库启动时优先读这三个入口文件。风格系统可以独立分析插画，也可以采用 ztt1 信息图交接流程。

## 三种入口

| 场景 | 操作 |
|---|---|
| 网页大模型 | 将 [SYSTEM.md](SYSTEM.md) 和参考图或风格档案拖进支持文件、图片的对话。输入「启动风格分析和克隆系统」 |
| 从仓库启动 | 将本目录放入自己的仓库。在对话中给模型仓库地址、分支或提交及 SYSTEM.md 路径。模型需要能访问这些资料，也可直接上传文件 |
| 用记忆调用 | 按 [MEMORY.md](MEMORY.md) 登记触发语、协议、档案版本和文件地址。在新对话用风格 ID 调用，并核实模型实际取得的档案 |

仓库根目录有现行项目入口时，可将整套文件放到子目录。调用时提供明确路径，例如 `style-system/SYSTEM.md`。只用网页版时，上传单独的 SYSTEM.md 即可开始。要迁移已有风格，同时提供它的完整档案。

## 从开始到复用

1. 新风格从参考分析开始。填入 [风格档案模板](templates/style.profile.json)，用不同主题交叉验证核心规则。
2. 给新主题填写 [任务模板](templates/theme.task.json)，按照项目规格和实际主体映射每条风格规则。
3. 具备条件后输出四个文件。如需复用模板，从同一风格档案生成带占位符的四版。再生成候选图，按 SYSTEM.md 的验收表检查。

分析证据、核心规则和新主题承载对象分别记录，使风格可以跨任务调用。双语数据和共享规格只填写一次，四版从它派生。模板保留抽象核心与条件，即用版只使用已经适配的规则。JSON 中的英文字段名和规则编号保持稳定，准确文案以原文传递。语言表达、参考使用和图像效果仍需要各自核对。

## 已归档案例

[案例索引](cases/README.md)收录经用户确认的风格分析与克隆案例。

## 自带样例

[候选风格档案](examples/style.profile.json) 用假设的「夜间车站插画」文字参考展示十三项分析和规则提取。相同版本用于两个差异明显的任务：

| 任务 | 核心映射 | 条件变化 | 四版 |
|---|---|---|---|
| [海岸夜航](examples/lighthouse.task.json) | 暖焦点为灯塔灯室，冷色环境为海天 | R04 启用。左上预留标题，精确保留「海岸夜航」 | [灯塔四版](examples/lighthouse-prompts/) |
| [温室夜景](examples/greenhouse.task.json) | 暖焦点为园艺灯，冷色环境为玻璃和叶簇 | R04 不适用。没有上图文案，横幅重新组织空间 | [温室四版](examples/greenhouse-prompts/) |
| 待填的新主题 | 四个提示词保留抽象规则正文 | 条件规则注明何时应用 | [通用四版](examples/general-prompts/) |

示例状态为候选风格。验证范围为结构、导出及条件规则分流。示例图未生成，跨模型和跨主题的视觉保持需通过实图验收。

## 可选的本地导出

需要 Python 3，无额外依赖。进入本目录后执行：

```bash
python3 export_prompts.py --profile examples/style.profile.json --task examples/lighthouse.task.json --output output/lighthouse
python3 export_prompts.py --profile examples/style.profile.json --task examples/greenhouse.task.json --output output/greenhouse
python3 export_prompts.py --profile examples/style.profile.json --template --output output/general
```

输出为 `prompt.zh.json`、`prompt.en.json`、`prompt.zh.short.txt` 和 `prompt.zh.full.txt`。脚本检查数据结构和必保规则是否映射，任务核心冲突、版本不符或使用占位符时会报错。脚本按已填写的双语内容生成文本。中英描述是否忠实、条件规则是否判定正确，由分析或审查环节按证据复核。

课程依据为项目的《风格课程讲义》。复用了三层读图、十三项分析、六字段、主题替换和单变量修订。1.0 增加一套适用于网页、仓库与记忆的启动协议，并为四版提示词提供统一导出。

## 风格字段补充

- [字段参数词典与去内容化](%E5%AD%97%E6%AE%B5%E5%8F%82%E6%95%B0%E8%AF%8D%E5%85%B8%E4%B8%8E%E5%8E%BB%E5%86%85%E5%AE%B9%E5%8C%96.md)
