# Changelog

## [Unreleased]

## [0.1.3] - 2026-12-21

- 按 `docs/specification` v0.1.3 新增「用户故事地图」模型：`StoryMap` / `Journey` / `Placement`（`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 与四个审计属性）及 `StoryMap.Validate`（UUID、旅程唯一与父子引用、层级不成环、落点引用、同一故事只占一个位置）。
- 许可统一为 Apache 2.0：新增包内 LICENSE（Apache License 2.0 全文），README 同步。

## [0.1.2] - 2026-12-21

- 按 `docs/specification` v0.1.2 实现「反馈—用户故事关联」模型：`FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）。多对多，关系不写进两端，同一对只连一次。
- 规格文档迁入 `users/`，反馈与故事不再靠同名配对；同步更新模型注释里的规格路径与配对说法。

## [0.1.1] - 2026-12-20

- 按 `docs/specification` v0.1.1 为「反馈」与「用户故事」增加审计属性：`created_by`、`updated_by`（用户 UUID），`created_at`、`updated_at`（ISO 8601 日期时间，带时区偏移）；审计键不进内容。
- 更新规格示例与属性测试：反馈为 2 个内容属性 + 4 个审计属性。

## [0.1.0] - 2026-12-20

- 初始化 `quanttide_operation` 包（领域名与版本常量）与测试。
- 按 `docs/specification` 实现「反馈」与「用户故事」模型，JSON 键与规格一致：`Feedback`（id、content）；`Story`（id、name、label、story.who/what/why、criteria.given/when/then）。
- `Story.Validate` 判规格里能落到数据上的要求：三段缺一不算故事；验收至少一条且每条有 given 与 then（when 可省）。
- 新增规格示例解析测试与非法故事用例。
