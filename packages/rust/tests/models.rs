use quanttide_operation::{Criterion, Feedback, FeedbackToStory, Story, StoryBody};

// 取自规格 docs/specification/users/feedback.md 的示例。
const FEEDBACK_EXAMPLE: &str = r#"{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:12:00+08:00",
  "updated_at": "2026-12-20T18:45:00+08:00"
}"#;

// 取自规格 docs/specification/users/story.md 的示例。
const STORY_EXAMPLE: &str = r#"{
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
}"#;

// 取自规格 docs/specification/users/relation.md 的示例。
const RELATION_EXAMPLE: &str = r#"{
  "id": "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10",
  "feedback_id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "story_id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T18:50:00+08:00",
  "updated_at": "2026-12-20T18:50:00+08:00"
}"#;

fn body() -> StoryBody {
    StoryBody {
        who: "课程负责人".into(),
        what: "诊断断层".into(),
        why: "省去蓝图".into(),
    }
}

fn criterion() -> Criterion {
    Criterion {
        given: "已有旧课".into(),
        when: None,
        then: "报出断层".into(),
    }
}

fn make_story() -> Story {
    Story {
        id: "id".into(),
        name: "name".into(),
        label: "label".into(),
        story: body(),
        criteria: vec![criterion()],
        created_by: "f6a427c9-3590-4908-a7ae-16070646634a".into(),
        updated_by: "f6a427c9-3590-4908-a7ae-16070646634a".into(),
        created_at: "2026-12-20T17:05:00+08:00".into(),
        updated_at: "2026-12-20T18:40:00+08:00".into(),
    }
}

#[test]
fn feedback_from_spec_example() {
    let f: Feedback = serde_json::from_str(FEEDBACK_EXAMPLE).expect("反馈示例应能解析");
    assert_eq!(f.id, "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8");
    assert!(!f.content.is_empty());
    assert_eq!(f.created_by, "f6a427c9-3590-4908-a7ae-16070646634a");
    assert_eq!(f.created_at, "2026-12-20T17:12:00+08:00");
    assert!(!f.updated_by.is_empty());
    assert!(!f.updated_at.is_empty());
}

// 内容属性只有 id、content 两个；审计四键只记谁在什么时候动过，不进内容。
#[test]
fn feedback_has_two_content_attributes() {
    let f: Feedback = serde_json::from_str(FEEDBACK_EXAMPLE).expect("反馈示例应能解析");
    let value = serde_json::to_value(&f).expect("序列化应成功");
    let object = value.as_object().expect("反馈应序列化为对象");

    assert_eq!(object.len(), 6, "反馈应有 2 个内容属性 + 4 个审计属性");
    for key in [
        "id",
        "content",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    ] {
        assert!(object.contains_key(key), "缺键 {key}");
    }
}

#[test]
fn story_from_spec_example_validates() {
    let s: Story = serde_json::from_str(STORY_EXAMPLE).expect("故事示例应能解析");
    assert_eq!(s.name, "new-course-diagnosis");
    assert_eq!(s.criteria.len(), 1);
    assert!(s.criteria[0].when.is_some());
    assert_eq!(s.created_by, "f6a427c9-3590-4908-a7ae-16070646634a");
    assert_eq!(s.created_at, "2026-12-20T17:05:00+08:00");
    assert!(!s.updated_by.is_empty());
    assert!(!s.updated_at.is_empty());
    assert!(s.validate().is_ok());
}

#[test]
fn when_optional_and_omitted_on_serialize() {
    let s = make_story();
    assert!(s.validate().is_ok());
    let json = serde_json::to_string(&s).expect("序列化应成功");
    assert!(
        !json.contains("\"when\""),
        "缺少触发环节时不应写出 when：{json}"
    );
}

#[test]
fn story_validate_rejects() {
    let mut missing_who = make_story();
    missing_who.story.who.clear();
    assert!(missing_who.validate().is_err());

    let mut missing_what = make_story();
    missing_what.story.what.clear();
    assert!(missing_what.validate().is_err());

    let mut missing_why = make_story();
    missing_why.story.why.clear();
    assert!(missing_why.validate().is_err());

    let mut no_criteria = make_story();
    no_criteria.criteria.clear();
    assert!(no_criteria.validate().is_err());

    let mut missing_given = make_story();
    missing_given.criteria[0].given.clear();
    assert!(missing_given.validate().is_err());

    let mut missing_then = make_story();
    missing_then.criteria[0].then.clear();
    assert!(missing_then.validate().is_err());
}

#[test]
fn feedback_to_story_from_spec_example() {
    let rel: FeedbackToStory = serde_json::from_str(RELATION_EXAMPLE).expect("关联示例应能解析");
    assert_eq!(rel.id, "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10");
    assert_eq!(rel.feedback_id, "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8");
    assert_eq!(rel.story_id, "81f857d4-99df-46c4-977f-16c6e4e0a20f");
    assert_eq!(rel.created_at, "2026-12-20T18:50:00+08:00");
    assert!(!rel.updated_by.is_empty());
    assert!(!rel.updated_at.is_empty());
}

// 关联只有两端引用与四个审计键，不复制原话或提炼结果。
#[test]
fn feedback_to_story_shape() {
    let rel: FeedbackToStory = serde_json::from_str(RELATION_EXAMPLE).expect("关联示例应能解析");
    let value = serde_json::to_value(&rel).expect("序列化应成功");
    let object = value.as_object().expect("关联应序列化为对象");

    assert_eq!(object.len(), 7, "关联应有两端引用 + 4 个审计属性");
    for key in [
        "id",
        "feedback_id",
        "story_id",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    ] {
        assert!(object.contains_key(key), "缺键 {key}");
    }
}
