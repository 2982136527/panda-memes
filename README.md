# 熊猫头龙图表情包库

## 结构
- `raw/`：全部图片（jpg / png / gif 动图），平铺不分子目录
- `index.json`：索引，每条含 `file`、`caption`（文件名文案）、`mood`、`tags`、`animated`、`size_bytes`
- `build_index.py`：重新生成索引的脚本

## 情绪分类（mood）
`angry` 怼人 / `happy` 开心得意 / `sad` 委屈难过 / `thinking` 疑惑思考 / `begging` 撒娇讨好 / `leaving` 告辞溜了 / `neutral` 其他

## 取用方式
先按 `mood` / `tags` / `caption` 关键词在 `index.json` 里检索，再从 `raw/` 取对应图片交付。

## 备注
图片为个人收集的网络梗图，仅限私人聊天使用；仓库保持私有，不对外公开分发。
