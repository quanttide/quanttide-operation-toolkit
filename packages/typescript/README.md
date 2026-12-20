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

反馈与用户故事按 `docs/specification` 建模，JSON 键与规格一致；两者多对多，用 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）表示关联：

```ts
import { validateStory, type Story } from "quanttide-operation";

const story: Story = /* 解析自规格示例的 JSON */;
// 通过返回 null，否则返回中文原因
const error = validateStory(story);
```

## 开发

```bash
npm ci
npm run typecheck
npm test
```

## 许可

[Apache 2.0](../../LICENSE)
