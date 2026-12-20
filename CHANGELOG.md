# Changelog

## [Unreleased]

## [0.1.1] - 2026-12-20

- 跟随 `docs/specification` v0.1.1：Go、TypeScript、Rust、Dart 四个包的「反馈」与「用户故事」增加审计属性 `created_by`、`updated_by`、`created_at`、`updated_at`；契约向量与五语言版本升到 0.1.1（Python 仍为骨架）。
- 发布 `go/v0.1.1`、`typescript/v0.1.1`、`rust/v0.1.1`、`dart/v0.1.1`。

## [0.1.0] - 2026-12-20

- 初始化标准库仓库：Python、Rust、TypeScript、Dart、Go 五个语言包骨架（领域名与版本常量 + 冒烟测试）。
- 加入契约：`tests/contract/package.json` 向量 + 五语言契约测试 + `scripts/contract.sh`（清单与向量一致性）。
- 加入五个发布工作流 `release-{python,rust,typescript,dart,go}.yml`：质量门禁（标签／清单／CHANGELOG 一致 → 语言检查 → 契约 → 打包预检）→ 注册表发布 → 补 GitHub Release。
- Go 包按 `docs/specification` 实现「反馈」「用户故事」模型：`Feedback`（id、content）、`Story`（id、name、label、story.who/what/why、criteria.given/when/then）与 `Story.Validate`（三段缺一不算故事、验收必须能判）。
- TypeScript、Rust、Dart 三个包按 `docs/specification` 实现同样的「反馈」「用户故事」模型与校验，JSON 键与规格一致。
- 发布 `go/v0.1.0`、`typescript/v0.1.0`、`rust/v0.1.0`、`dart/v0.1.0`：Go 模块别名标签 `packages/go/v0.1.0`；TypeScript、Rust、Dart 分别发布到 npm、crates.io、pub.dev。
- 修正 `release-go.yml` 的版本解析（按 `go/vX.Y.Z`）；补齐 Dart 包 LICENSE 以满足 pub 发布校验。
