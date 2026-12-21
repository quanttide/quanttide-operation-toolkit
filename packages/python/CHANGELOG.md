# Changelog

## [Unreleased]

## [0.1.2] - 2026-12-21

- 按 `docs/specification` v0.1.3 新增「用户故事地图」模型：`StoryMap` / `Journey` / `Placement`（`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 与四个审计属性）及 `StoryMap.validate`（UUID、旅程唯一与父子引用、层级不成环、落点引用、同一故事只占一个位置）。
- 许可统一为 Apache 2.0：清单声明改为 Apache-2.0，新增包内 LICENSE（Apache License 2.0 全文），README 同步。

## [0.1.1] - 2026-12-21

- 按 `docs/specification` v0.1.2 实现「反馈—用户故事关联」模型：`FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）。多对多，关系不写进两端，同一对只连一次。
- 规格文档迁入 `users/`，反馈与故事不再靠同名配对；同步更新模型注释里的规格路径与配对说法。

## [0.1.0] - 2026-12-20

- 初始化 Python 包骨架：`quanttide_operation` 模块（领域名与版本）与测试。
- 按 `docs/specification` v0.1.1 实现「反馈」与「用户故事」模型：`Feedback`、`Story` / `StoryBody` / `Criterion`（from_dict/to_dict）与 `Story.validate`（三段缺一不算故事、验收必须能判）。
- 反馈与用户故事均含审计属性 `created_by`、`updated_by`、`created_at`、`updated_at`；反馈内容属性仍只有 `id`、`content`。
- 新增规格示例解析测试与非法故事用例。
