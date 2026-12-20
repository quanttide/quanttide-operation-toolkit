# Changelog

## [Unreleased]

## [0.1.1] - 2026-12-20

- 按 `docs/specification` v0.1.1 为「反馈」与「用户故事」增加审计属性：`created_by`、`updated_by`（用户 UUID），`created_at`、`updated_at`（ISO 8601 日期时间，带时区偏移）；审计键不进内容。
- 更新规格示例与属性测试：反馈为 2 个内容属性 + 4 个审计属性。

## [0.1.0] - 2026-12-20

- 初始化 Rust 库骨架：领域常量与版本导出。
- 按 `docs/specification` 实现「反馈」与「用户故事」模型：`Feedback`、`Story` / `StoryBody` / `Criterion`（serde 派生）与 `Story::validate`（三段缺一不算故事、验收必须能判）。
- 新增规格示例解析测试与非法故事用例。
