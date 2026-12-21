# quanttide-operation Rust 库

产品运营领域 Rust 语言工具包。

## 安装

在 `Cargo.toml` 中添加：

```toml
[dependencies]
quanttide-operation = "0.1.3"
```

## 使用

```rust
use quanttide_operation::{DOMAIN, VERSION};

println!("{DOMAIN} v{VERSION}");
```

反馈、用户故事与用户故事地图按 `docs/specification` 建模，JSON 键与规格一致；反馈与用户故事多对多，用 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）表示关联：

```rust
use quanttide_operation::{Story, StoryMap};

let story: Story = serde_json::from_str(raw)?;
let story_map: StoryMap = serde_json::from_str(raw_map)?;

// 通过返回 Ok，否则返回中文原因
story.validate()?;
story_map.validate()?;
```

- `StoryMap`（用户故事地图）：遵循 Jeff Patton 的 User Story Mapping 方法，`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 加四个审计属性；`validate` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用存在、同一故事只占一个位置。

## 测试

```bash
cargo test
```

## 许可

Apache-2.0
