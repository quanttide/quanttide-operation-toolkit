"""用户故事模型，规格见 quanttide-operation/docs/specification/users/story.md。

用户故事是把一条原始反馈提炼成「谁、要什么、为什么」三段，再附上能判过的
验收条件的结构化叙述；它是加工品，不是原话，与反馈经 FeedbackToStory 关联。
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any


@dataclass
class StoryBody:
    """三段式对象，缺一不算故事。"""

    #: 谁：要这个能力的角色。
    who: str

    #: 什么：角色要拿到的能力，一句说清。
    what: str

    #: 为什么：拿到之后换到什么；说不出来，说明这个故事还不该做。
    why: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "StoryBody":
        """从 JSON 解析三段式对象。"""
        return cls(who=data["who"], what=data["what"], why=data["why"])

    def to_dict(self) -> dict[str, str]:
        """序列化为 JSON。"""
        return {"who": self.who, "what": self.what, "why": self.why}


@dataclass
class Criterion:
    """一条验收：给定前提，当触发，则应得到可判过或判不过的结果。"""

    #: 给定：前提。
    given: str

    #: 则应：可判过或判不过的结果。
    then: str

    #: 当：触发；没有触发环节的条件可省这一键。
    when: str | None = None

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Criterion":
        """从 JSON 解析一条验收。"""
        return cls(given=data["given"], then=data["then"], when=data.get("when"))

    def to_dict(self) -> dict[str, Any]:
        """序列化为 JSON；没有触发环节时不写 when。"""
        result: dict[str, Any] = {"given": self.given}
        if self.when is not None:
            result["when"] = self.when
        result["then"] = self.then
        return result


@dataclass
class Story:
    """用户故事。"""

    #: 故事的唯一标识（UUID），生成一次就不再改，名字换了它也不换。
    id: str

    #: 故事的 slug，与文件名一致。
    name: str

    #: 故事名，短名词短语，用在索引与故事地图的格子里。
    label: str

    #: 三段式：谁、什么、为什么。
    story: StoryBody

    #: 验收条件，一条一个场景。
    criteria: list[Criterion]

    #: 建档的人（用户 UUID），由系统写入。
    created_by: str

    #: 最后一次改动的人（用户 UUID），由系统写入。
    updated_by: str

    #: 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    created_at: str

    #: 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
    updated_at: str

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Story":
        """从 JSON 解析用户故事。"""
        return cls(
            id=data["id"],
            name=data["name"],
            label=data["label"],
            story=StoryBody.from_dict(data["story"]),
            criteria=[Criterion.from_dict(c) for c in data["criteria"]],
            created_by=data["created_by"],
            updated_by=data["updated_by"],
            created_at=data["created_at"],
            updated_at=data["updated_at"],
        )

    def to_dict(self) -> dict[str, Any]:
        """序列化为 JSON。"""
        return {
            "id": self.id,
            "name": self.name,
            "label": self.label,
            "story": self.story.to_dict(),
            "criteria": [c.to_dict() for c in self.criteria],
            "created_by": self.created_by,
            "updated_by": self.updated_by,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    def validate(self) -> str | None:
        """按规格判一条故事是否成立。

        覆盖规格里能落到数据上的两条要求：

        - 三段缺一不算故事——who、what、why 都要在；
        - 验收必须能判——至少一条验收，每条要有 given 与 then（when 可省）。

        加工品、事实可回查这两条要求靠流程把住，数据判不了，故不在此处。

        通过返回 None，否则返回中文原因。
        """
        for name, value in (
            ("谁（who）", self.story.who),
            ("什么（what）", self.story.what),
            ("为什么（why）", self.story.why),
        ):
            if not value:
                return f"用户故事缺少{name}"

        if not self.criteria:
            return f"用户故事至少要一条验收，当前 {len(self.criteria)} 条"
        for i, criterion in enumerate(self.criteria, start=1):
            if not criterion.given:
                return f"第 {i} 条验收缺少给定（given）"
            if not criterion.then:
                return f"第 {i} 条验收缺少则应（then）"
        return None
