# Changelog

## [Unreleased]

## [0.1.0] - 2026-12-20

- 初始化 TypeScript 包骨架：`quanttide-operation` 入口（领域名与版本常量）与测试。
- 按 `docs/specification` 实现「反馈」与「用户故事」模型：`Feedback`（id、content）、`Story`（id、name、label、story.who/what/why、criteria.given/when/then）与 `validateStory`（三段缺一不算故事、验收必须能判）。
- 新增规格示例解析测试与非法故事用例。
