"""反馈—用户故事关联模型，规格见 quanttide-operation/docs/specification/users/relation.md。

一条记录连一条反馈与一条故事：关系不写进两端，单独的关联记录才是事实所在。
多对多——一条反馈可以支撑多条故事，一条故事也可以由多条反馈支撑。
关联只负责连接，不复制原话，也不复制提炼结果。
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass
class FeedbackToStory:
    """反馈与用户故事之间的一条关联记录。"""

    #: 关联记录的唯一标识（UUID），生成一次就不再改。
    id: str

    #: 指向反馈（UUID）。
    feedback_id: str

    #: 指向用户故事（UUID）。
    story_id: str

    #: 建立关联的人（用户 UUID），由系统写入。
    created_by: str

    #: 最后一次改动关联的人（用户 UUID），由系统写入。
    updated_by: str

    #: 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    created_at: str

    #: 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    updated_at: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "FeedbackToStory":
        """从 JSON 解析关联记录。"""
        return cls(
            id=data["id"],
            feedback_id=data["feedback_id"],
            story_id=data["story_id"],
            created_by=data["created_by"],
            updated_by=data["updated_by"],
            created_at=data["created_at"],
            updated_at=data["updated_at"],
        )

    def to_dict(self) -> dict[str, str]:
        """序列化为 JSON：两端引用加四个审计键。"""
        return {
            "id": self.id,
            "feedback_id": self.feedback_id,
            "story_id": self.story_id,
            "created_by": self.created_by,
            "updated_by": self.updated_by,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
