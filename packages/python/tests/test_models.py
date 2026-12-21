import json

from quanttide_operation import (
    Criterion,
    Feedback,
    FeedbackToStory,
    Story,
    StoryBody,
    StoryMap,
)

# 取自规格 docs/specification/users/feedback.md 的示例。
FEEDBACK_EXAMPLE = """{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:12:00+08:00",
  "updated_at": "2026-12-20T18:45:00+08:00"
}"""

# 取自规格 docs/specification/users/story.md 的示例。
STORY_EXAMPLE = """{
  "id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "name": "new-course-diagnosis",
  "label": "新课衔接诊断",
  "story": {
    "who": "课程负责人",
    "what": "在衔接关系未定时，让 AI 基于已有课程数据诊断新课的衔接断层",
    "why": "不必先想清衔接蓝图，就能判断新课该补什么"
  },
  "criteria": [
    {
      "given": "课程云里已有「AI 编程」「生产实习」两门课",
      "when": "我说要上线软件工程课、还没想好衔接",
      "then": "报出软件工程课与「AI 编程」或「生产实习」之间至少一处衔接断层，断层指某个软件工程规范概念在旧课没教、新课也没接上"
    }
  ],
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:05:00+08:00",
  "updated_at": "2026-12-20T18:40:00+08:00"
}"""

# 取自规格 docs/specification/users/relation.md 的示例。
RELATION_EXAMPLE = """{
  "id": "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10",
  "feedback_id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "story_id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T18:50:00+08:00",
  "updated_at": "2026-12-20T18:50:00+08:00"
}"""

# 取自规格 docs/specification/users/map.md 的示例。
MAP_EXAMPLE = """{
  "id": "8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f",
  "journeys": [
    {
      "id": "b3c1d2e4-5f6a-4b7c-8d9e-0f1a2b3c4d5e",
      "label": "收录反馈",
      "parent": null
    },
    {
      "id": "c4d2e3f5-6a7b-4c8d-9e0f-1a2b3c4d5e6f",
      "label": "整理故事",
      "parent": null
    },
    {
      "id": "d5e3f4a6-7b8c-4d9e-8f0a-2b3c4d5e6f70",
      "label": "配对反馈",
      "parent": "c4d2e3f5-6a7b-4c8d-9e0f-1a2b3c4d5e6f"
    },
    {
      "id": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081",
      "label": "组织地图",
      "parent": null
    },
    {
      "id": "f7a5b6c8-9d0e-4f1a-8b2c-4d5e6f708192",
      "label": "看产品全貌",
      "parent": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081"
    }
  ],
  "placements": [
    {
      "story_id": "75dd638b-4cc7-489f-b7bf-bb99269665e8",
      "journey_id": "b3c1d2e4-5f6a-4b7c-8d9e-0f1a2b3c4d5e"
    },
    {
      "story_id": "04c960e3-139b-4b2e-94f8-64400e8af016",
      "journey_id": "d5e3f4a6-7b8c-4d9e-8f0a-2b3c4d5e6f70"
    },
    {
      "story_id": "1c9799de-0c60-4ae3-9f2e-fab537c82d73",
      "journey_id": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081"
    }
  ],
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-21T18:40:00+08:00",
  "updated_at": "2026-12-21T18:40:00+08:00"
}"""

BODY = StoryBody(who="课程负责人", what="诊断断层", why="省去蓝图")


def make_story(*, story: StoryBody = BODY, criteria: list[Criterion] | None = None) -> Story:
    return Story(
        id="id",
        name="name",
        label="label",
        story=story,
        criteria=criteria if criteria is not None else [Criterion(given="已有旧课", then="报出断层")],
        created_by="f6a427c9-3590-4908-a7ae-16070646634a",
        updated_by="f6a427c9-3590-4908-a7ae-16070646634a",
        created_at="2026-12-20T17:05:00+08:00",
        updated_at="2026-12-20T18:40:00+08:00",
    )


def test_feedback_from_spec_example():
    data = json.loads(FEEDBACK_EXAMPLE)
    feedback = Feedback.from_dict(data)
    assert feedback.id == "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8"
    assert feedback.content
    assert feedback.created_by == "f6a427c9-3590-4908-a7ae-16070646634a"
    assert feedback.created_at == "2026-12-20T17:12:00+08:00"


def test_feedback_has_two_content_attributes():
    feedback = Feedback.from_dict(json.loads(FEEDBACK_EXAMPLE))
    assert set(feedback.to_dict()) == {
        "id",
        "content",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    }


def test_story_from_spec_example_validates():
    story = Story.from_dict(json.loads(STORY_EXAMPLE))
    assert story.name == "new-course-diagnosis"
    assert len(story.criteria) == 1
    assert story.criteria[0].when is not None
    assert story.created_by == "f6a427c9-3590-4908-a7ae-16070646634a"
    assert story.created_at == "2026-12-20T17:05:00+08:00"
    assert story.validate() is None


def test_when_optional_and_omitted():
    story = make_story()
    assert story.validate() is None
    assert "when" not in story.to_dict()["criteria"][0]


def test_story_validate_rejects():
    assert make_story(story=StoryBody(who="", what=BODY.what, why=BODY.why)).validate() is not None
    assert make_story(story=StoryBody(who=BODY.who, what="", why=BODY.why)).validate() is not None
    assert make_story(story=StoryBody(who=BODY.who, what=BODY.what, why="")).validate() is not None
    assert make_story(criteria=[]).validate() is not None
    assert make_story(criteria=[Criterion(given="", then="报出断层")]).validate() is not None
    assert make_story(criteria=[Criterion(given="已有旧课", then="")]).validate() is not None


def test_relation_from_spec_example():
    rel = FeedbackToStory.from_dict(json.loads(RELATION_EXAMPLE))
    assert rel.id == "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10"
    assert rel.feedback_id == "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8"
    assert rel.story_id == "81f857d4-99df-46c4-977f-16c6e4e0a20f"
    assert rel.created_at == "2026-12-20T18:50:00+08:00"


def test_relation_connects_two_ends_with_audit():
    rel = FeedbackToStory.from_dict(json.loads(RELATION_EXAMPLE))
    assert set(rel.to_dict()) == {
        "id",
        "feedback_id",
        "story_id",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    }


def make_map() -> StoryMap:
    return StoryMap.from_dict(json.loads(MAP_EXAMPLE))


def test_map_from_spec_example():
    story_map = make_map()
    assert story_map.id == "8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f"
    assert len(story_map.journeys) == 5
    assert story_map.journeys[2].parent == story_map.journeys[1].id
    assert len(story_map.placements) == 3
    assert story_map.placements[1].journey_id == story_map.journeys[2].id
    assert story_map.created_at == "2026-12-21T18:40:00+08:00"
    assert story_map.validate() is None


def test_map_shape():
    story_map = make_map()
    data = story_map.to_dict()
    assert set(data) == {
        "id",
        "journeys",
        "placements",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    }
    assert set(data["journeys"][0]) == {"id", "label", "parent"}
    assert data["journeys"][0]["parent"] is None
    assert set(data["placements"][0]) == {"story_id", "journey_id"}


def test_map_preserves_array_order():
    story_map = make_map()
    data = story_map.to_dict()
    assert [j["label"] for j in data["journeys"]] == [
        "收录反馈",
        "整理故事",
        "配对反馈",
        "组织地图",
        "看产品全貌",
    ]
    assert [p["story_id"] for p in data["placements"]] == [
        "75dd638b-4cc7-489f-b7bf-bb99269665e8",
        "04c960e3-139b-4b2e-94f8-64400e8af016",
        "1c9799de-0c60-4ae3-9f2e-fab537c82d73",
    ]


def test_map_validate_rejects():
    invalid_id = make_map()
    invalid_id.id = "not-a-uuid"
    assert invalid_id.validate() is not None

    duplicate_journey = make_map()
    duplicate_journey.journeys[1].id = duplicate_journey.journeys[0].id
    assert duplicate_journey.validate() is not None

    missing_parent = make_map()
    missing_parent.journeys[2].parent = "f6a427c9-3590-4908-a7ae-16070646634a"
    assert missing_parent.validate() is not None

    cycle = make_map()
    cycle.journeys[0].parent = cycle.journeys[1].id
    cycle.journeys[1].parent = cycle.journeys[0].id
    assert cycle.validate() is not None

    missing_journey = make_map()
    missing_journey.placements[0].journey_id = "missing"
    assert missing_journey.validate() is not None

    duplicate_story = make_map()
    duplicate_story.placements[1].story_id = duplicate_story.placements[0].story_id
    assert duplicate_story.validate() is not None

    invalid_story = make_map()
    invalid_story.placements[0].story_id = "not-a-uuid"
    assert invalid_story.validate() is not None
