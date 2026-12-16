# Plus 变更记录（相对上游 0.2.0）

本分支基于 `alk233/xiumi-assistant` v0.2.0（MIT），保留原始历史与许可。Plus 的目标是让插件在秀米当前编辑器（2026-12）上重新具备「新建推文 → 独立段落 → 图片 → 模板组件 → 对齐 → 保存读回」的完整闭环。

## 0.3.1 — 组件审美编排（2026-12-15 ~ 2026-12-16）

### 新增

- **组件锚点插入**：`xiumi_component` 支持顶层或逐组件的 `afterText` / `position`，在打开模板库前先把光标定位到目标文字之后，组件会落在该段落之后；`xiumi_asset insert` 同样支持 `afterText` / `position`。批量 `components` 带锚点时，每个组件的锚点必须不同（相同锚点请分开调用），避免插入顺序抖动。
- **组件槽位清单**：`xiumi_component` 每个组件返回 `slots`，包含 `slotIndex`、`cellIndex`、`path`、`text`、`originalText`、`filled`、`empty`、`style`。同时修复了组件插入后因 Angular scope path 整体后移，导致插入点后的正文段落被误报为新增槽位的问题；`slots` 现在只包含组件内部文字格。
- **模板库视觉预览**：`xiumi_template list/search` 支持 `preview=true`，在模板库打开时返回当前页截图路径，便于按实际缩略图选择；返回后仍会关闭弹窗，不遮挡保存。
- **审美组件配方**：`xiumi_guide` 返回 `aestheticGuidance`（主题色、3–5 类组件配方、`afterText`/`slots`/`preview` 用法、字号与颜色上限）；新增 [AESTHETIC_PLAYBOOK.md](AESTHETIC_PLAYBOOK.md)，`detail=full` 时一并返回。
- **组件审核增强**：`xiumi_review` 的 `metrics` 新增 `componentHistory`、`componentKinds` 和有效装饰统计；当本次插入了模板组件时，装饰节奏会按标题/分割线/卡片/引导关注等组件角色计入，并新增“类型单一”“同一模板重复过多”“占位文字未填”的检查。
- **已有内容搬进模板（`xiumi_wrap`）**：新增第 19 个工具。先用 `xiumi_component` 插入带内容槽的组件（建议在来源范围之后），再把该组件正文槽的 `slots[].path` 作为 `slotPath`，用 `fromText` / `toText` 指定顶层文本范围；工具会把槽内占位项替换为来源的顶层文本/图片 item，保留独立 cell 与来源样式，并把组件移动到原内容位置。实测 3 段文字 + 1 张图片整体搬入 88963 后 `saveVerified=true`。
- **艺术标题检索增强**：`xiumi_template list/search` 支持 `query=艺术字/艺术标题/美术字/装饰标题`，自动展开为文字纹理/文字阴影/渐变标题/动态标题/图片标题等真实检索词，合并去重（最多 50 条）；新增 `pages=1–10` 控制每个关键词翻页，返回 `expandedQueries` 与 `pagesFetched`。`xiumi_component` 用别名查询时需要先通过 `xiumi_template` 拿到 `templateId`。
- **容量计数准确**：`xiumi_quota` 读取「我的图文」Angular 控制器的 `totalShowCount` 作为文件总数，不再只数首屏卡片；实测清理后图文 25/30、图库 60/100，均 `unknown:false`。达到上限时仍保留 `Camus:Failed_OutOfLimit` 的可读错误提示。

### 组件图片槽与模板内容槽

- **图片槽识别**：`xiumi_component` 每个组件返回 `imageSlots`（Xiumi 原生 image cell 的 path/src/宽高）。实测组件内图片确实是带 `cell.src` 的原生 image cell（如 `...comps:1.col2:0.img1`）。
- **图片替换**：`setImages` 支持按 `slotIndex` / `path` / `originalSrc` 选中图片槽，用图库 `imageId` 或 `url` 替换；也支持插入后用 `xiumi_image_insert slotPath=...` 再替换。直接设置 Angular image cell 的 `src` 后，Xiumi 保存可持久化。
- **内容卡多段**：`setText` 映射新增 `paragraphs` 字符串数组；写入模板内容槽的多个 `<p>` 会在保存后保留。适合把文章正文真正放进卡片内容槽。
- **保存语义修正**：图片 src 的 `https://` 与 Xiumi 保存后的 `//` 统一视为同一资源；修复直接替换图片槽后模型读回被判为不一致的问题。
- **账号容量与保存错误**：文件数量改读「我的图文」页 Angular 的 `totalShowCount`，图库读容量文案；保存被服务端拒绝时保留 `serverError` 并给出可读提示。实测容量满时新建保存返回 `403 Camus:Failed_OutOfLimit`，清理测试稿后新建保存恢复。

### 要求记录

- **R18（审美偏好）** 已记入 `docs/HARD_RULES.md` 与 `xiumi_guide` 的 hardRules 摘要：标题和各种小标题尽量用秀米模板库的艺术字/文字纹理/渐变/图文标题组件，正文尽量装进卡片等模板组件；这只是用户要求记录，不新增自动校验或功能性门禁。

### 实测

- 新建 `745468783`「冬日里的绿色校园」：标题 89137/89139 + 分割线 85216 + 卡片 88963 + 2 张图库图片，按锚点顺序排版；保存 `saveVerified=true`。
- 标题 89137 的 2 个 slots、标题 89139 的 1 个 slots、卡片 88963 的 2 个 slots 均按原文准确填充；单独用 3 段测试稿验证 `slots` 不再把后一段正文算进去。
- `afterText` 将标题插到图注之后、分割线插到第二张图注之后、卡片插到收束段之后；`xiumi_asset afterText` 把免费云朵形状插到第一段之后。
- `preview=true` 成功返回模板库截图；`aestheticGuidance` 随 `xiumi_guide` 返回。
- `node --test` 65 pass；`pytest` 42 passed / 7 subtests（新增 `tests/test_wrap_and_quota.py`）；`privacy-check` PASS。
- 在已保存的 `745474721` 上实测：`setText.paragraphs` 写入卡片内容槽 + `setImages(slotIndex=0,imageId=5551782668)`，之后 `xiumi_image_insert(slotPath=..., imageId=5551782669)` 再替换另一个图片槽；保存 `saveVerified=true`，独立读回与图片/多段内容一致。
- `xiumi_wrap` 实测：临时稿中 3 段顶层正文 + 1 张图库图片，整体搬入 88963 的正文槽；内容与图片顺序保留、占位项被替换、组件位于原正文位置；保存 `saveVerified=true`（`745827793` 已清理）。
- `xiumi_wrap` 经宿主工具调用（两段正文，临时稿 `745830472`）也成功移动并保存 `saveVerified=true`；首次发现返回字段未被输出 schema 声明（`slotPath/fromText/toText/replacedTargetItem` 已补），修复后再次宿主调用返回 `ok:true, wrapped:true, sourceCount:2`。两次临时稿均已清理/丢弃。
- `xiumi_template search query=艺术字`：展开 5 个检索词，返回相关免费标题模板（含文字纹理/描边/立体字/渐变标题等），50 条上限；`pages=2` 多页读取 50 条且去重为 50 个唯一 ID；`expandedQueries`、`pagesFetched` 返回正确。
- `xiumi_quota status`：清理后图文 `used=25, limit=30, remaining=5, unknown=false`；图库在无恢复提示时读到 `used=60, limit=100, remaining=40, unknown=false`。若图库读取遇到「上次未保存草稿」恢复提示，会安全返回 `unknown` 并说明原因，不自动替用户恢复/丢弃。

### 仍存在的限制

- 图片槽会被替换，但尺寸/裁切/圆角/约束沿用模板原样；比例不合的图片可能被裁切或变形，需根据模板选择图片。
- **`xiumi_wrap` 的边界**：只能搬顶层文本/图片项，来源范围中间不能有其它组件；`fromText`/`toText` 必须唯一匹配顶层正文；要求先插好带内容槽的组件并传正确正文槽 `slotPath`。搬入项保留自身样式，不继承被替换槽的字体/底色。已通过模型移动实现并验证保存持久化，但不是 Xiumi 原生 UI 的一键功能。
- 用 `setText.paragraphs` 写入模板内容槽的多个 `<p>` 仍在同一个 Xiumi cell 内；需要“每段独立 cell”时改走 `xiumi_wrap`（来源段保持独立 cell）或拆成多个卡片/组件。
- 测试账号文件保存数量曾达到 30/30（`403 Camus:Failed_OutOfLimit`）；已清理测试创建的文件并验证新建恢复，当前 25/30。回收站中的测试删除项不影响新建。
- `componentHistory` 是当前桥接会话内的记录；重新打开旧文章后为空。组件审核的丰富度/装饰判断对旧文章不如本次新插入的组件可靠。
- 评分规则仍以字号、颜色、段距、文本装饰为主，组件带来的视觉分量只能部分反映；最终以截图和模型对账为准。

## 修复

- **多段写入**：`xiumi_write` 的 HTML 正文改为逐段创建原生文本 cell，再统一写回每格 HTML 与样式；修复全部段落塞进一个 cell、重复段和样式写入失败的问题。
- **compose create**：统一走独立 cell 创建流程；修复首段重复、`写入原生文本 cell 样式失败` 和空稿读回问题。图片 block 使用 `assetId` 时现在能正确插入已上传图库图片。
- **保存读回**：新增叶子级语义签名（文本/样式/图片/形状顺序），忽略秀米保存时对 wrapper group、空占位 cell 的结构重排；完整模型哈希仍保留在 `saveEvidence` 中，但不再单独把一次正常保存误判为失败。
- **模板/素材库面板**：操作前切回「图文模板」并清理可见弹窗；只读模板列表结束后自动关闭弹窗，避免遮挡保存/新建。组合使用「分类 + 关键词」时按目录词汇本地过滤（秀米 UI 中两者互斥）。
- **组件文字填充**：不传 `original` 时按文档顺序跳过空文本和纯数字徽章，选择第一个可填文字格；多个映射依次取下一个。
- **打开旧稿**：`article_open(... discard=true)` 现在按参数处理上次未保存草稿的恢复弹窗。
- **删除图片 cell**：实际删除必须显式 `confirm=true`，接入指南门禁、会话归属和 revision 检查；`dryRun=true` 仍可只统计。
- **菜单状态**：素材库/模板库切换不再导致 `xiumi_component` 找不到模板或 `文章保存` 被弹窗拦截。

## 新增能力

- **显式对齐**：
  - `xiumi_write`：`paragraphs` 接受字符串或 `{text, align}`；顶层 `align` 作为默认值。
  - `xiumi_compose`：heading/paragraph/quote block 支持 `align`。
  - `xiumi_edit`：`set_cell` 支持 `align` 快捷参数。
  - 取值：`left` / `center` / `right` / `justify`。
- 保存证据新增 `expectedSemanticSignature` / `actualSemanticSignature`。
- 新增 Node 对齐测试与 Python 语义保存测试。

## 本次回归

在 DSH 0.3.0-rc.2、Windows + 系统 Edge、秀米实时页面上：

- 多段 `xiumi_write`：5 段 → 5 个独立 cell，left/center/right/justify 均生效。
- `xiumi_compose create`：8 个文本块 + 2 张图库图片；标题/正文/引用/图片顺序正确并保存成功。
- 图片：上传、单图按锚点插入、manifest 批量插入（2/2）均成功。
- 模板组件：免费组件插入与占位文字替换成功；从图片素材库切回模板库后组件仍可插入。
- 保存：模型哈希因秀米规范化发生差异时，语义签名一致可以确认保存；再次保存/读回一致。
- 单元测试：`node --test` 64 pass；`pytest` 30 passed / 7 subtests。

## 仍存在的限制

- 依赖秀米 Web 编辑器内部 Angular 模型与 DOM，秀米前端改版仍可能使选择器失效。
- 模板库“分类 + 关键词”本地过滤基于秀米目录/标签词汇，标签不规范的模板可能漏掉或误收。
- `xiumi_delete_cells` 统计包含组件内可定位到的图片，执行前务必 `dryRun` + `inspect`。
- 多锚点图片批量插入后仍需人工核对顺序。
