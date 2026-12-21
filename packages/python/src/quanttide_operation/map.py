"""用户故事地图模型，规格见 quanttide-operation/docs/specification/users/map.md。

遵循 Jeff Patton 的 User Story Mapping 方法：横轴是用户旅程的位置，纵轴表达
同一旅程位置下故事的优先级。地图只记位置，不抄故事正文；总结与交付切片不进地图。
"""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

_UUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)


def _is_uuid(value: str) -> bool:
    """按规格判一个字符串是否为 UUID。"""
    return bool(_UUID_PATTERN.fullmatch(value))


@dataclass
class Journey:
    """地图上的一个用户旅程位置。"""

    #: 旅程位置的唯一标识（UUID），生成一次就不再改。
    id: str

    #: 旅程位置名，短名词短语，一行读得完。
    label: str

    #: 父旅程位置的 id；顶层位置为 None。
    parent: str | None

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Journey":
        """从 JSON 解析旅程位置。"""
        return cls(id=data["id"], label=data["label"], parent=data.get("parent"))

    def to_dict(self) -> dict[str, Any]:
        """序列化为 JSON；顶层位置的 parent 写 null。"""
        return {"id": self.id, "label": self.label, "parent": self.parent}


@dataclass
class Placement:
    """一条用户故事在地图上的落点。"""

    #: 指向已建档的用户故事（UUID）。
    story_id: str

    #: 指向 journeys 中的一个旅程位置（UUID）。
    journey_id: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Placement":
        """从 JSON 解析落点。"""
        return cls(story_id=data["story_id"], journey_id=data["journey_id"])

    def to_dict(self) -> dict[str, str]:
        """序列化为 JSON。"""
        return {"story_id": self.story_id, "journey_id": self.journey_id}


@dataclass
class StoryMap:
    """用户故事地图：已建档用户故事按用户旅程位置排成的二维图。"""

    #: 地图的唯一标识（UUID），生成一次就不再改。
    id: str

    #: 用户旅程骨架，定义横轴；同级位置按数组顺序排。
    journeys: list[Journey]

    #: 故事落点，同时定义同一旅程位置下的纵轴顺序。
    placements: list[Placement]

    #: 建档的人（用户 UUID），由系统写入。
    created_by: str

    #: 最后一次改动的人（用户 UUID），由系统写入。
    updated_by: str

    #: 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    created_at: str

    #: 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    updated_at: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "StoryMap":
        """从 JSON 解析用户故事地图。"""
        return cls(
            id=data["id"],
            journeys=[Journey.from_dict(j) for j in data["journeys"]],
            placements=[Placement.from_dict(p) for p in data["placements"]],
            created_by=data["created_by"],
            updated_by=data["updated_by"],
            created_at=data["created_at"],
            updated_at=data["updated_at"],
        )

    def to_dict(self) -> dict[str, Any]:
        """序列化为 JSON。"""
        return {
            "id": self.id,
            "journeys": [j.to_dict() for j in self.journeys],
            "placements": [p.to_dict() for p in self.placements],
            "created_by": self.created_by,
            "updated_by": self.updated_by,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    def validate(self) -> str | None:
        """按规格判一张地图是否成立。

        覆盖规格里能落到数据上的数据约束：UUID、旅程位置 id 唯一、parent 引用
        存在且层级不成环、落点引用存在的旅程位置、同一故事只占一个位置。
        故事是否已建档要对照故事库，本模型判不了，留给调用方。

        通过返回 None，否则返回中文原因。
        """
        if not _is_uuid(self.id):
            return f"地图 id 不是有效 UUID：{self.id}"

        journeys_by_id: dict[str, Journey] = {}
        for index, journey in enumerate(self.journeys, start=1):
            if not _is_uuid(journey.id):
                return f"第 {index} 个旅程位置的 id 不是有效 UUID：{journey.id}"
            if journey.id in journeys_by_id:
                return f"旅程位置 id 重复：{journey.id}"
            journeys_by_id[journey.id] = journey

        for index, journey in enumerate(self.journeys, start=1):
            if journey.parent is None:
                continue
            if journey.parent not in journeys_by_id:
                return (
                    f"第 {index} 个旅程位置的 parent 指向不存在的旅程位置："
                    f"{journey.parent}"
                )

        for journey in self.journeys:
            visited = {journey.id}
            parent = journey.parent
            while parent is not None:
                if parent in visited:
                    return f"旅程位置存在循环引用：{journey.id}"
                visited.add(parent)
                parent = journeys_by_id[parent].parent

        story_ids: set[str] = set()
        for index, placement in enumerate(self.placements, start=1):
            if placement.journey_id not in journeys_by_id:
                return (
                    f"第 {index} 个落点的 journey_id 指向不存在的旅程位置："
                    f"{placement.journey_id}"
                )
            if not _is_uuid(placement.story_id):
                return f"第 {index} 个落点的 story_id 不是有效 UUID：{placement.story_id}"
            if placement.story_id in story_ids:
                return f"同一故事在地图上出现多次：{placement.story_id}"
            story_ids.add(placement.story_id)

        return None
