# Java 全栈 · 人话知识地图

把 **Java 基础（26 章）/ Spring Boot（63 章）/ Spring Cloud（55 章）/ 主流中间件（57 章）** 共 **201 章** 课件与知识点，压成一页可搜索的静态地图。

- 每章：一句话本质 → 4—7 条必须记住的要点 → 必要处的代码块 → 踩坑提示
- 左侧栏 201 条导航 + 关键词搜索，滚动自动高亮
- 127 章来自 `java-basic` / `spring-boot` / `spring-cloud` 课件；74 章（Cloud 45—61、中间件 1—57）无课件，按通用知识整理
- 纯单文件、无外部依赖，离线可用

## 在线访问

**https://lyg666s.github.io/java-course-site/**

## 仓库结构

```
index.html      # 全部内容（自包含，无 CDN 依赖）
chapters.md     # 201 章勾选清单（★必啃 / ☆常用）
.nojekyll       # 跳过 Jekyll 处理
```

## 更新方式

本站由生成器产出：源片段在本地 `java/.build/parts/`，改完执行 `python3 .build/build.py` 重新生成，
再把 `00-Java全栈人话地图.html` 复制成 `index.html`、`00-章节清单.md` 复制成 `chapters.md`，
最后运行：

```bash
python3 deploy.py
```

`deploy.py` 通过 GitHub API 提交（本机 git 走 HTTPS 会被代理拦），等价于 push 到 `main` 和 `gh-pages`。
也可以直接在 GitHub 网页上编辑/上传文件。

## 说明

内容用于学习索引，不替代原课件。章节编号沿用课程原编号（Cloud 39—44 未提供，编号有跳跃）。
