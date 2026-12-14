# 1.5.2 构建与验证记录

2026-12-14。合入上游 Transformer(1.5.2) 及后续 main 提交 86aa1b4211ff4a664ecb091458bab45e92933032。
- 新增 HTML/HTM、Excel XLSX/XLSM/XLTX/XLTM、CSV；集成文件选择、Finder、批量筛选、递归、原名输出，保留原件保护。旧式 XLS 不支持。
- 合入 DOCX run 内图片/分页符、Big5 检测、EPUB 失败报告、PDF 图片与色块顺序修复；同步字表和结巴资源。lxml 升至 6.2.1，更新许可证。
- 源码环境通过 1.5.2 新字形及词组回归、七种配置及六处歧义跨度检查。
- 两种命名方式下，HTML、CSV、XLSX、TXT、SRT、ASS、LRC、DOCX、EPUB、文字层 PDF，以及 DOCX 混合图片/分页符专项测试，共 22 项通过。XLSX 检查文字内容、原工作表名和数值保留；未逐一验证宏工作簿或模板。
- verify_batch.py 原有递归、文件类型、覆盖确认、设置保存与原件保护测试通过。未单独做复杂 PDF 图层、损坏 EPUB 或全部编码情形的专项验证。
- Apple Silicon、macOS 27.3（26C60）、Python 3.13.18，隔离锁定依赖与干净 Git archive 构建。最终 DMG 镜像校验、只读挂载、版本、签名完整性、包内自检及离屏 GUI 启动检查通过。
- 包内 41 份字表、配置和结巴资源与构建源码逐份字节一致；219 个 Mach-O 均为 arm64，最高最低系统要求 macOS 27.0。
- 适用 Apple Silicon、macOS 27+；ad-hoc 签名，未经 Apple 公证。离屏验证不等于人工验收；未替换已安装应用。
