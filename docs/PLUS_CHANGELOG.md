# Plus 变更记录（相对上游 0.2.0）

本分支基于 `alk233/xiumi-assistant` v0.2.0（MIT），保留原始历史与许可。Plus 的目标是让插件在秀米当前编辑器（2026-12）上重新具备「新建推文 → 独立段落 → 图片 → 模板组件 → 对齐 → 保存读回」的完整闭环。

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
