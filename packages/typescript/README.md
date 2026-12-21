# quanttide-operation

产品运营标准库（TypeScript 包）——产品运营领域的共享能力。

## 安装

```bash
npm install quanttide-operation
```

## 使用

```ts
import { DOMAIN, VERSION } from "quanttide-operation";

console.log(`${DOMAIN} v${VERSION}`);
```

反馈、用户故事与用户故事地图按 `docs/specification` 建模，JSON 键与规格一致；反馈与用户故事多对多，用 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）表示关联：

```ts
import { validateStory, validateStoryMap, type Story, type StoryMap } from "quanttide-operation";

const story: Story = /* 解析自规格示例的 JSON */;
const storyMap: StoryMap = /* 解析自规格示例的 JSON */;

// 通过返回 null，否则返回中文原因
const error = validateStory(story);
const mapError = validateStoryMap(storyMap);
```

- `StoryMap`（用户故事地图）：遵循 Jeff Patton 的 User Story Mapping 方法，`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 加四个审计属性；`validateStoryMap` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用存在、同一故事只占一个位置。

## 开发

```bash
npm ci
npm run typecheck
npm test
```

## 许可

[Apache 2.0](../../LICENSE)
