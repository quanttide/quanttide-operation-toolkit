# quanttide-operation Rust 库

产品运营领域 Rust 语言工具包。

## 安装

在 `Cargo.toml` 中添加：

```toml
[dependencies]
quanttide-operation = "0.1.2"
```

## 使用

```rust
use quanttide_operation::{DOMAIN, VERSION};

println!("{DOMAIN} v{VERSION}");
```

反馈与用户故事按 `docs/specification` 建模，JSON 键与规格一致；两者多对多，用 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）表示关联：

```rust
use quanttide_operation::Story;

let story: Story = serde_json::from_str(raw)?;
// 通过返回 Ok，否则返回中文原因
story.validate()?;
```

## 测试

```bash
cargo test
```

## 许可

Apache-2.0
