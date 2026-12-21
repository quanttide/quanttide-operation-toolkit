//! 用户故事地图模型，规格见 quanttide-operation/docs/specification/users/map.md。
//!
//! 遵循 Jeff Patton 的 User Story Mapping 方法：横轴是用户旅程的位置，纵轴表达
//! 同一旅程位置下故事的优先级。地图只记位置，不抄故事正文；总结与交付切片不进地图。

use std::collections::{HashMap, HashSet};

use serde::{Deserialize, Serialize};

fn is_uuid(value: &str) -> bool {
    let bytes = value.as_bytes();
    if bytes.len() != 36 {
        return false;
    }
    bytes.iter().enumerate().all(|(index, byte)| match index {
        8 | 13 | 18 | 23 => *byte == b'-',
        _ => byte.is_ascii_hexdigit(),
    })
}

/// 地图上的一个用户旅程位置。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Journey {
    /// 旅程位置的唯一标识（UUID），生成一次就不再改。
    pub id: String,

    /// 旅程位置名，短名词短语，一行读得完。
    pub label: String,

    /// 父旅程位置的 id；顶层位置为 `None`。
    pub parent: Option<String>,
}

/// 一条用户故事在地图上的落点。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Placement {
    /// 指向已建档的用户故事（UUID）。
    pub story_id: String,

    /// 指向 `journeys` 中的一个旅程位置（UUID）。
    pub journey_id: String,
}

/// 用户故事地图：已建档用户故事按用户旅程位置排成的二维图。
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct StoryMap {
    /// 地图的唯一标识（UUID），生成一次就不再改。
    pub id: String,

    /// 用户旅程骨架，定义横轴；同级位置按数组顺序排。
    pub journeys: Vec<Journey>,

    /// 故事落点，同时定义同一旅程位置下的纵轴顺序。
    pub placements: Vec<Placement>,

    /// 建档的人（用户 UUID），由系统写入。
    pub created_by: String,

    /// 最后一次改动的人（用户 UUID），由系统写入。
    pub updated_by: String,

    /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub created_at: String,

    /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    pub updated_at: String,
}

impl StoryMap {
    /// 按规格判一张地图是否成立。
    ///
    /// 覆盖规格里能落到数据上的数据约束：UUID、旅程位置 id 唯一、parent 引用
    /// 存在且层级不成环、落点引用存在的旅程位置、同一故事只占一个位置。
    /// 故事是否已建档要对照故事库，本模型判不了，留给调用方。
    pub fn validate(&self) -> Result<(), String> {
        if !is_uuid(&self.id) {
            return Err(format!("地图 id 不是有效 UUID：{}", self.id));
        }

        let mut journeys_by_id: HashMap<&str, &Journey> = HashMap::new();
        for (i, journey) in self.journeys.iter().enumerate() {
            if !is_uuid(&journey.id) {
                return Err(format!(
                    "第 {} 个旅程位置的 id 不是有效 UUID：{}",
                    i + 1,
                    journey.id
                ));
            }
            if journeys_by_id.contains_key(journey.id.as_str()) {
                return Err(format!("旅程位置 id 重复：{}", journey.id));
            }
            journeys_by_id.insert(journey.id.as_str(), journey);
        }

        for (i, journey) in self.journeys.iter().enumerate() {
            if let Some(parent) = &journey.parent
                && !journeys_by_id.contains_key(parent.as_str())
            {
                return Err(format!(
                    "第 {} 个旅程位置的 parent 指向不存在的旅程位置：{}",
                    i + 1,
                    parent
                ));
            }
        }

        for journey in &self.journeys {
            let mut visited: HashSet<&str> = HashSet::from([journey.id.as_str()]);
            let mut parent = journey.parent.as_deref();
            while let Some(id) = parent {
                if !visited.insert(id) {
                    return Err(format!("旅程位置存在循环引用：{}", journey.id));
                }
                parent = journeys_by_id.get(id).and_then(|j| j.parent.as_deref());
            }
        }

        let mut story_ids: HashSet<&str> = HashSet::new();
        for (i, placement) in self.placements.iter().enumerate() {
            if !journeys_by_id.contains_key(placement.journey_id.as_str()) {
                return Err(format!(
                    "第 {} 个落点的 journey_id 指向不存在的旅程位置：{}",
                    i + 1,
                    placement.journey_id
                ));
            }
            if !is_uuid(&placement.story_id) {
                return Err(format!(
                    "第 {} 个落点的 story_id 不是有效 UUID：{}",
                    i + 1,
                    placement.story_id
                ));
            }
            if !story_ids.insert(placement.story_id.as_str()) {
                return Err(format!("同一故事在地图上出现多次：{}", placement.story_id));
            }
        }

        Ok(())
    }
}
