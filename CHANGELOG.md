# Changelog

## [Unreleased]

## [0.1.1] - 2026-12-21

- 按 `docs/specification` v0.1.3 为五个语言包新增「用户故事地图」模型 `StoryMap`（`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 与四个审计属性），并加 `validate` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用、同一故事只占一个位置。

- 许可统一为 Apache 2.0：五个语言包的清单、README 与包内 LICENSE 对齐（随本版本发布）。
- 发布 `python/v0.1.2`、`go/v0.1.3`、`rust/v0.1.3`、`typescript/v0.1.3`、`dart/v0.1.3`（只递增 patch）。

- 按 `docs/specification` v0.1.2 为五个语言包增加「反馈—用户故事关联」模型 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性），多对多、关系不写进两端。
- 规格文档迁入 `users/`，反馈与故事不再靠同名配对；各包模型注释的规格路径与配对说法同步更新。
- 发布 `python/v0.1.1`、`go/v0.1.2`、`rust/v0.1.2`、`typescript/v0.1.2`、`dart/v0.1.2`（只递增 patch）。

## [0.1.0] - 2026-12-20

- 初始化标准库仓库：Python、Rust、TypeScript、Dart、Go 五个语言包骨架（领域名与版本常量 + 冒烟测试）。
- 加入五个发布工作流 `release-{python,rust,typescript,dart,go}.yml`：质量门禁（标签／清单／CHANGELOG 一致 → 语言检查 → 打包预检）→ 注册表发布 → 补 GitHub Release。
- Go 包按 `docs/specification` 实现「反馈」「用户故事」模型：`Feedback`（id、content）、`Story`（id、name、label、story.who/what/why、criteria.given/when/then）与 `Story.Validate`（三段缺一不算故事、验收必须能判）。
- TypeScript、Rust、Dart 三个包按 `docs/specification` 实现同样的「反馈」「用户故事」模型与校验，JSON 键与规格一致。
- 发布 `go/v0.1.0`、`typescript/v0.1.0`、`rust/v0.1.0`、`dart/v0.1.0`：Go 模块别名标签 `packages/go/v0.1.0`；TypeScript、Rust、Dart 分别发布到 npm、crates.io、pub.dev。
- 修正 `release-go.yml` 的版本解析（按 `go/vX.Y.Z`）；补齐 Dart 包 LICENSE 以满足 pub 发布校验。
- 跟随 `docs/specification` v0.1.1：Go、TypeScript、Rust、Dart 四个包的「反馈」与「用户故事」增加审计属性 `created_by`、`updated_by`、`created_at`、`updated_at`；发布 `go/v0.1.1`、`typescript/v0.1.1`、`rust/v0.1.1`、`dart/v0.1.1`。
- Python 包按 `docs/specification` v0.1.1 实现「反馈」「用户故事」模型与 `Story.validate`，五个语言包实现齐平；发布 `python/v0.1.0`。
- 各语言包版本各自独立：Python `0.1.0`，Go、TypeScript、Rust、Dart `0.1.1`；不设跨语言版本向量。
