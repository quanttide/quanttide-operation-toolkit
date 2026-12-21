//! quanttide-operation Rust 库
//!
//! 产品运营领域 Rust 语言工具包。

pub mod feedback;
pub mod map;
pub mod relation;
pub mod story;

pub use feedback::Feedback;
pub use map::{Journey, Placement, StoryMap};
pub use relation::FeedbackToStory;
pub use story::{Criterion, Story, StoryBody};

/// 领域英文名
pub const DOMAIN: &str = "product-operation";

/// 包版本（取自 `Cargo.toml`）
pub const VERSION: &str = env!("CARGO_PKG_VERSION");
