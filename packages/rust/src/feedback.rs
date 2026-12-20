//! 反馈模型，规格见 quanttide-operation/docs/specification/users/feedback.md。
//!
//! 内容属性只有 `id` 与 `content` 两个——内容每多一个键，就多一处可以背离原话的地方。
//! 四个审计属性只记谁在什么时候动过，不进内容。
//! 加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。

use serde::{Deserialize, Serialize};

/// 反馈：创始人对一处软件体验的原始判断，未经加工。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Feedback {
    /// 反馈的唯一标识（UUID），生成一次就不再改。
    pub id: String,

    /// 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
    pub content: String,

    /// 建档的人（用户 UUID），由系统写入。
    pub created_by: String,

    /// 最后一次改动的人（用户 UUID），由系统写入。
    pub updated_by: String,

    /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub created_at: String,

    /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub updated_at: String,
}
