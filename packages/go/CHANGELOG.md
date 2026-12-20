# Changelog

## [Unreleased]

## [0.1.0] - 2026-12-20

- 初始化 `quanttide_operation` 包（领域名与版本常量）与测试。
- 按 `docs/specification` 实现「反馈」与「用户故事」模型，JSON 键与规格一致：`Feedback`（id、content）；`Story`（id、name、label、story.who/what/why、criteria.given/when/then）。
- `Story.Validate` 判规格里能落到数据上的要求：三段缺一不算故事；验收至少一条且每条有 given 与 then（when 可省）。
- 新增规格示例解析测试与非法故事用例。
