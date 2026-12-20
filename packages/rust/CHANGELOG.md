# Changelog

## [Unreleased]

## [0.1.0] - 2026-12-20

- 初始化 Rust 库骨架：领域常量与版本导出。
- 按 `docs/specification` 实现「反馈」与「用户故事」模型：`Feedback`、`Story` / `StoryBody` / `Criterion`（serde 派生）与 `Story::validate`（三段缺一不算故事、验收必须能判）。
- 新增规格示例解析测试与非法故事用例。
