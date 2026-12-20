//! 用户故事模型，规格见 quanttide-operation/docs/specification/users/story.md。
//!
//! 用户故事是把一条原始反馈提炼成「谁、要什么、为什么」三段，再附上能判过的
//! 验收条件的结构化叙述；它是加工品，不是原话，与反馈经 `FeedbackToStory` 关联。

use serde::{Deserialize, Serialize};

/// 用户故事。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Story {
    /// 故事的唯一标识（UUID），生成一次就不再改，名字换了它也不换。
    pub id: String,

    /// 故事的 slug，与文件名一致。
    pub name: String,

    /// 故事名，短名词短语，用在索引与故事地图的格子里。
    pub label: String,

    /// 三段式：谁、什么、为什么。
    pub story: StoryBody,

    /// 验收条件，一条一个场景。
    pub criteria: Vec<Criterion>,

    /// 建档的人（用户 UUID），由系统写入。
    pub created_by: String,

    /// 最后一次改动的人（用户 UUID），由系统写入。
    pub updated_by: String,

    /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub created_at: String,

    /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub updated_at: String,
}

/// 三段式对象，缺一不算故事。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct StoryBody {
    /// 谁：要这个能力的角色。
    pub who: String,

    /// 什么：角色要拿到的能力，一句说清。
    pub what: String,

    /// 为什么：拿到之后换到什么；说不出来，说明这个故事还不该做。
    pub why: String,
}

/// 一条验收：给定前提，当触发，则应得到可判过或判不过的结果。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Criterion {
    /// 给定：前提。
    pub given: String,

    /// 当：触发；没有触发环节的条件可省这一键。
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub when: Option<String>,

    /// 则应：可判过或判不过的结果。
    pub then: String,
}

impl Story {
    /// 按规格判一条故事是否成立。
    ///
    /// 覆盖规格里能落到数据上的两条要求：
    /// - 三段缺一不算故事——`who`、`what`、`why` 都要在；
    /// - 验收必须能判——至少一条验收，每条要有 `given` 与 `then`（`when` 可省）。
    ///
    /// 加工品、事实可回查这两条要求靠流程把住，数据判不了，故不在此处。
    pub fn validate(&self) -> Result<(), String> {
        let segments = [
            ("谁（who）", &self.story.who),
            ("什么（what）", &self.story.what),
            ("为什么（why）", &self.story.why),
        ];
        for (name, value) in segments {
            if value.is_empty() {
                return Err(format!("用户故事缺少{name}"));
            }
        }

        if self.criteria.is_empty() {
            return Err(format!(
                "用户故事至少要一条验收，当前 {} 条",
                self.criteria.len()
            ));
        }
        for (i, c) in self.criteria.iter().enumerate() {
            if c.given.is_empty() {
                return Err(format!("第 {} 条验收缺少给定（given）", i + 1));
            }
            if c.then.is_empty() {
                return Err(format!("第 {} 条验收缺少则应（then）", i + 1));
            }
        }
        Ok(())
    }
}
