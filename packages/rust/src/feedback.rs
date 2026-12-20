//! 反馈模型，规格见 quanttide-operation/docs/specification/feedbacks。
//!
//! 只有 `id` 与 `content` 两个属性——每多一个键，就多一处可以背离原话的地方。
//! 加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。

use serde::{Deserialize, Serialize};

/// 反馈：创始人对一处软件体验的原始判断，未经加工。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Feedback {
    /// 反馈的唯一标识（UUID），生成一次就不再改。
    pub id: String,

    /// 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
    pub content: String,
}
