# EXT-2026-001｜Our Process 曲线流程：外部逐图研究

> 依据[参考仓库源案例](https://github.com/fengbaifan/Infographic-Style-Repository/tree/main/02-信息图形类型案例/05-流程图型-Process/案例/CASE-0002-Our-Process-曲线流程信息图/)。原作者及公开再发布许可未核实。**本仓库没有复制PNG文件**，不视作本地已归档图片。本报告为原创梳理，基于参考库的观测记录与表格。

## A 数据结构
主分类是编年型的**步骤顺序**，表现标签是流程型，不是有时间刻度的时间轴。五阶段转录：Brief→Research→Study→Proposals→Delivery。基础阶段表5行×3列（`stage_id,order_key,stage_name`）；关系表5行×5列（`relation_id,source_stage_id,target_stage_id,relation_type,evidence_level`）：4条主推进边与1条根据画面反向虚线推断的反馈边。该反馈**不是已核实业务规则**。

## B 统计图形
这是节点边流程结构，不是统计折线图；没有可靠的时间、工作量、绩效量。图中红圆数量与阶段数不同，不可将红圆面积解释为数值。参考材料附6行×6列图像标记表，记录圆形像素质心与大小，只供几何研究，不代表业务数字。

## C 视觉编码
米白背景承托，灰绿曲线导览阅读，红色圆形成停顿和视觉节拍，虚线／箭头区分返程，黑色行人构成“人在路径上行进”的具象隐喻。曲线空间起伏帮助标题错落放置，但弧线长度不表示真实时长。

| 视觉通道 | 图上怎么画 | 表达什么 | 怎么读与核对 |
| --- | --- | --- | --- |
| 路径 | 灰绿曲线 | 把 Brief 到 Delivery 串成视觉主线 | 顺标题和曲线追踪，弧长没有时长尺度 |
| 虚线与箭头 | 折返段及末端方向箭头 | 折返提示可能的回顾关系，末端箭头指阅读出口 | 反馈业务规则仍属图面推断 |
| 强调色 | 米白底上的红圆 | 形成停顿与节拍 | 红圆并非与五阶段一一配对，也无面积刻度 |
| 具象图符与文字 | 黑色行人及阶段标题 | 人物强化行进比喻，标题标识阶段 | 占位文字不可转录为真实任务 |

## D 信息架构
阶段实体表、连接关系表、图形标记表要分别存放。大面积 Lorem ipsum 文字是占位段落，不能凭此补造任务解释。若复刻新图，可以另行增加前置条件、交付物、负责人等字段，但这不是原图事实。

## E 视觉叙事
左上标题进入→沿曲线经历五阶段→中途回返暗示修正→右侧方向箭头导向出口。读者可理解过程的推进和回顾，不能据此认定现实中的各阶段耗时或人员职责。

## 制作方法与可复用原则
先建立阶段与边关系→绘制连续路径→安排节点与解释卡片→区别主线和反馈线→加入少量主题符号→校验标题顺序、箭头含义、可读性。单例方法观察：**曲线可承担叙事顺序，节点承担阅读节拍；没有数值映射的节点大小只能表示版式强调**。

来源：[原外部分析](https://github.com/fengbaifan/Infographic-Style-Repository/tree/main/02-信息图形类型案例/05-流程图型-Process/案例/CASE-0002-Our-Process-曲线流程信息图/分析.md)｜[原外部数据](https://github.com/fengbaifan/Infographic-Style-Repository/tree/main/02-信息图形类型案例/05-流程图型-Process/案例/CASE-0002-Our-Process-曲线流程信息图/基础数据集.csv)。请勿将此处摘要当作原始作品授权。

## 读者测试与格式塔观察

主曲线利用良好连续性串联步骤，反馈虚线在交叉处仍可能串读。先用现有稿要求读者指出起点、找出反馈边并说出它回到哪一步，再只改线型或方向标记做对照。记录正确性、用时和误解理由。目前只有图面分析，实际读者测试未执行。

## 逐文件证据入口

| 参考材料 | 说明 |
|---|---|
| [00-案例概览与原图来源.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/00-%E6%A1%88%E4%BE%8B%E6%A6%82%E8%A7%88%E4%B8%8E%E5%8E%9F%E5%9B%BE%E6%9D%A5%E6%BA%90.md) | 分项分析来源 |
| [01-基础逻辑分析.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/01-%E5%9F%BA%E7%A1%80%E9%80%BB%E8%BE%91%E5%88%86%E6%9E%90.md) | 分项分析来源 |
| [02-基础数据集.csv](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/02-%E5%9F%BA%E7%A1%80%E6%95%B0%E6%8D%AE%E9%9B%86.csv) | 5 条数据行；字段 stage_id、order_key、stage_name。原值见来源。 |
| [02-基础数据集.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/02-%E5%9F%BA%E7%A1%80%E6%95%B0%E6%8D%AE%E9%9B%86.md) | 分项分析来源 |
| [02-流程关系.csv](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/02-%E6%B5%81%E7%A8%8B%E5%85%B3%E7%B3%BB.csv) | 5 条数据行；字段 relation_id、source_stage_id、target_stage_id、relation_type、evidence_level。原值见来源。 |
| [02-视觉标记.csv](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/02-%E8%A7%86%E8%A7%89%E6%A0%87%E8%AE%B0.csv) | 6 条数据行；字段 marker_id、center_x_px、center_y_px、width_px、height_px、shape。原值见来源。 |
| [03-统计图形分析.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/03-%E7%BB%9F%E8%AE%A1%E5%9B%BE%E5%BD%A2%E5%88%86%E6%9E%90.md) | 分项分析来源 |
| [04-视觉编码分析.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/04-%E8%A7%86%E8%A7%89%E7%BC%96%E7%A0%81%E5%88%86%E6%9E%90.md) | 分项分析来源 |
| [05-视觉叙事分析.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/05-%E8%A7%86%E8%A7%89%E5%8F%99%E4%BA%8B%E5%88%86%E6%9E%90.md) | 分项分析来源 |
| [07-Gestalt分析.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/07-Gestalt%E5%88%86%E6%9E%90.md) | 分项分析来源 |
| [08-信息轮盘测定.md](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/08-%E4%BF%A1%E6%81%AF%E8%BD%AE%E7%9B%98%E6%B5%8B%E5%AE%9A.md) | 分项分析来源 |
| [Our-Process-曲线式反馈流程信息图.png](https://github.com/fengbaifan/Infographic-Style-Repository/blob/de791bce5cc94f84cef9c022d04c5930cf2c1912/02-%E4%BF%A1%E6%81%AF%E5%9B%BE%E5%BD%A2%E7%B1%BB%E5%9E%8B%E6%A1%88%E4%BE%8B/05-%E6%B5%81%E7%A8%8B%E5%9B%BE%E5%9E%8B-Process/%E6%A1%88%E4%BE%8B/CASE-0001-Our-Process/Our-Process-%E6%9B%B2%E7%BA%BF%E5%BC%8F%E5%8F%8D%E9%A6%88%E6%B5%81%E7%A8%8B%E4%BF%A1%E6%81%AF%E5%9B%BE.png) | 外链图片，转存许可待核。 |
