"""反馈模型，规格见 quanttide-operation/docs/specification/users/feedback.md。

内容属性只有 id 与 content 两个——内容每多一个键，就多一处可以背离原话的地方。
四个审计属性只记谁在什么时候动过，不进内容。
加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass
class Feedback:
    """反馈：创始人对一处软件体验的原始判断，未经加工。"""

    #: 反馈的唯一标识（UUID），生成一次就不再改。
    id: str

    #: 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
    content: str

    #: 建档的人（用户 UUID），由系统写入。
    created_by: str

    #: 最后一次改动的人（用户 UUID），由系统写入。
    updated_by: str

    #: 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    created_at: str

    #: 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    updated_at: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Feedback":
        """从 JSON 解析反馈。"""
        return cls(
            id=data["id"],
            content=data["content"],
            created_by=data["created_by"],
            updated_by=data["updated_by"],
            created_at=data["created_at"],
            updated_at=data["updated_at"],
        )

    def to_dict(self) -> dict[str, str]:
        """序列化为 JSON：内容键 id、content，加四个审计键。"""
        return {
            "id": self.id,
            "content": self.content,
            "created_by": self.created_by,
            "updated_by": self.updated_by,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
