# 审美组件手册（Plus）

目标：用多种不同类别的秀米模板组件，把推文做得有层次、有节奏、美观丰富；但所有变化仍受主题色与版式统一约束。

## 1. 选一个主题，而不是一堆颜色

- 先定 1 个主题色（如森绿 `#3D6B4E`）+ 1 个中性底色（米白/浅灰）+ 1 个辅助色。
- 风格与色系用 `xiumi_write` / `xiumi_compose` 的 `stylePreset` + `colorTheme` 固定下来。
- 组件搜索用“主题词 + 类型词”，例如 `绿色 标题`、`绿色 卡片`、`绿色 分割线`；`xiumi_template` 支持“分类 + 关键词”组合过滤。

## 2. 组件配方

建议一篇推文使用 **3–5 类** 不同组件，而不是重复同一种标题/卡片：

| 角色 | 建议 |
|---|---|
| 主标题 / 章节标题 | 标题类免费组件；同一篇尽量不超过 2 种标题样式 |
| 分割线 | 1 个与主题色一致的免费分割线组件 |
| 卡片 / 引用 | 1 张文字卡片或引用卡；给正文一个视觉停顿 |
| 图片布局 / 素材 | 使用免费素材或已上传图库图片做图组/点缀 |
| 收束 | 居中署名或简短结束标记 |

约束：
- 同一模板尽量不超过 2 次；不要连续堆叠同类型组件。
- 全篇字号不超过 4 种、颜色不超过 4 种；正文颜色统一。
- 图片与图注相邻；不让装饰盖过正文。
- 所有模板占位文字都要替换，不让“点击输入文字”“作者巴金”等内容出现在成品里。

## 3. 标准操作顺序

1. `xiumi_guide action=guide` 读规则与 `aestheticGuidance`。
2. `xiumi_template search`（可带 `preview=true`）先看标题、标签、预览文字与模板库截图，再选组件。
3. 用 `xiumi_write` 写导语等普通正文段落；需要放进内容卡的章节，优先用带内容槽的模板卡片（从 `xiumi_component` 的 `setText.paragraphs` 直接把整段内容写进卡片），而不是先写裸段落再找位置搬。
4. 用 `xiumi_component` 的 `afterText` 把组件插到指定段落之后：
   - `afterText` 用该段落里唯一的一段文字；
   - 可用 `setText` 一次填多个占位：`{ original, text }`；`original` 用该槽位当前占位文字；
   - 内容卡正文用 `setText` 的 `paragraphs`（字符串数组）写进同一个内容槽；Xiumi 会保留多个 `<p>`，但它们是同一 cell 内的多段，不是多个顶层 cell；
   - 返回的 `slots` 列出新组件全部文字槽位、当前文字和填充状态；`imageSlots` 列出组件自带图片槽（path/src/尺寸）；
   - 插入时用 `setImages`（slotIndex/path + imageId 或 url）替换图片槽，也可以随后用 `xiumi_image_insert slotPath=... imageId=...` 替换。
5. 普通顶层图片用 `xiumi_image_insert` / `xiumi_image_manifest` 放到对应文字之后；图注单独成段。
6. `xiumi_edit` 调整对齐：正文 left/justify、标题和图注 center、署名 right/center。
7. `xiumi_browser screenshot` 看整体节奏；必要时用 `xiumi_edit` 调整。
8. `xiumi_articles save(confirm=true)` 并确认 `saveVerified:true`。
9. `xiumi_review` 看层级、颜色、段距、装饰建议；评分只作辅助，最终以截图核验为准。

## 4. 组件内图片槽与“内容进模板”

模板组件内部图片槽是 Xiumi 原生 image cell；插件可以替换其 `src`，并在保存读回中核验。使用时注意：
- `xiumi_component` 返回的 `imageSlots` 可能是图标、装饰图，也可能是内容照片槽；先看尺寸和 `src`，选对目标再替换，避免把内容照片塞进 20px 图标位。
- 替换图片会沿用模板给的尺寸、裁切、圆角、约束；图片比例不合适时可能被裁切，先选接近的模板或图。
- 替换后仍需 `xiumi_articles save(confirm=true)`，并确认 `saveVerified:true`；不要只看网页预览。
- **已写好的顶层段落/图片可用 `xiumi_wrap` 搬进内容卡**：先用 `xiumi_component` 插入带内容槽的卡片，推荐插在来源范围最后一项之后；把卡片正文槽的 `slots[].path` 作为 `slotPath`，用 `fromText` / `toText` 指定顶层文本范围，`confirm=true` 后执行。它会把占位项替换为来源的段落/图片，保留独立 cell 与源样式，并把卡片移动到原内容位置；来源区间不能包含其它组件，起止锚点需唯一。搬入后仍可用 `setImages`/`xiumi_image_insert` 处理卡片自身的装饰或图片槽。
- 两种进模板方式的结构不同：`setText.paragraphs` 写进同一内容槽的多个 `<p>` 共享一个 cell；`xiumi_wrap` 搬入的每个来源段落保留独立 cell。需要严格“一段一 cell”时用 `xiumi_wrap`；若使用 `setText.paragraphs`，向用户说明取舍。

## 5. 常见误区

- **只追数量**：同一屏出现三四个不同风格的标题会显得杂乱；每个组件都要有职责。
- **颜色漂移**：绿色主题里放红色边框卡片、粉色装饰、蓝色分割线，风格立刻散掉。
- **标题与正文同号**：标题字号至少明显高于正文；主标题与正文字号比建议 1.6 倍以上。
- **忘记填槽**：插入后先看 `slots`，把空槽和占位文案全部替换。
- **把组件当正文**：`slots` 中的模板文字（标题、卡片正文）要写真实内容，不能残留“节约用电小能手”等占位语。
