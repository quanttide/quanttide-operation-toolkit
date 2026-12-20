import json

from quanttide_operation import Criterion, Feedback, FeedbackToStory, Story, StoryBody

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
