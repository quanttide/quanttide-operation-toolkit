import 'dart:convert';

import 'package:quanttide_operation/quanttide_operation.dart';
import 'package:test/test.dart';

// 取自规格 docs/specification/users/feedback.md 的示例。
const _feedbackExample = '''
{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:12:00+08:00",
  "updated_at": "2026-12-20T18:45:00+08:00"
}
''';

// 取自规格 docs/specification/users/story.md 的示例。
const _storyExample = '''
{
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
}
''';

// 取自规格 docs/specification/users/relation.md 的示例。
const _relationExample = '''
{
  "id": "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10",
  "feedback_id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "story_id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T18:50:00+08:00",
  "updated_at": "2026-12-20T18:50:00+08:00"
}
''';

// 取自规格 docs/specification/users/map.md 的示例。
const _mapExample = '''
{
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
}
''';

const _body = StoryBody(who: '课程负责人', what: '诊断断层', why: '省去蓝图');

Story _makeStory({StoryBody story = _body, List<Criterion>? criteria}) => Story(
  id: 'id',
  name: 'name',
  label: 'label',
  story: story,
  criteria: criteria ?? const [Criterion(given: '已有旧课', then: '报出断层')],
  createdBy: 'f6a427c9-3590-4908-a7ae-16070646634a',
  updatedBy: 'f6a427c9-3590-4908-a7ae-16070646634a',
  createdAt: '2026-12-20T17:05:00+08:00',
  updatedAt: '2026-12-20T18:40:00+08:00',
);

void main() {
  test('反馈：规格示例解析', () {
    final f = Feedback.fromJson(
      jsonDecode(_feedbackExample) as Map<String, dynamic>,
    );
    expect(f.id, '3625a3c5-c54c-40ad-af9f-501a3f8b2dd8');
    expect(f.content, isNotEmpty);
    expect(f.createdBy, 'f6a427c9-3590-4908-a7ae-16070646634a');
    expect(f.createdAt, '2026-12-20T17:12:00+08:00');
  });

  test('反馈：内容属性只有 id、content 两个，另有四个审计键', () {
    final f = Feedback.fromJson(
      jsonDecode(_feedbackExample) as Map<String, dynamic>,
    );
    expect(
      f.toJson().keys.toSet(),
      equals({
        'id',
        'content',
        'created_by',
        'updated_by',
        'created_at',
        'updated_at',
      }),
    );
  });

  test('故事：规格示例判得过', () {
    final s = Story.fromJson(jsonDecode(_storyExample) as Map<String, dynamic>);
    expect(s.name, 'new-course-diagnosis');
    expect(s.criteria.length, 1);
    expect(s.criteria.first.when, isNotNull);
    expect(s.createdBy, 'f6a427c9-3590-4908-a7ae-16070646634a');
    expect(s.createdAt, '2026-12-20T17:05:00+08:00');
    expect(s.validate(), isNull);
  });

  test('故事：没有触发环节（when）可省并可判', () {
    expect(_makeStory().validate(), isNull);
  });

  test('故事：三段缺一判不过', () {
    expect(
      _makeStory(
        story: const StoryBody(who: '', what: '诊断断层', why: '省去蓝图'),
      ).validate(),
      isNotNull,
    );
    expect(
      _makeStory(
        story: const StoryBody(who: '课程负责人', what: '', why: '省去蓝图'),
      ).validate(),
      isNotNull,
    );
    expect(
      _makeStory(
        story: const StoryBody(who: '课程负责人', what: '诊断断层', why: ''),
      ).validate(),
      isNotNull,
    );
  });

  test('故事：无验收判不过', () {
    expect(_makeStory(criteria: const []).validate(), isNotNull);
  });

  test('故事：验收缺给定或则应判不过', () {
    expect(
      _makeStory(
        criteria: const [Criterion(given: '', then: '报出断层')],
      ).validate(),
      isNotNull,
    );
    expect(
      _makeStory(
        criteria: const [Criterion(given: '已有旧课', then: '')],
      ).validate(),
      isNotNull,
    );
  });

  test('关联：规格示例解析', () {
    final rel = FeedbackToStory.fromJson(
      jsonDecode(_relationExample) as Map<String, dynamic>,
    );
    expect(rel.feedbackId, '3625a3c5-c54c-40ad-af9f-501a3f8b2dd8');
    expect(rel.storyId, '81f857d4-99df-46c4-977f-16c6e4e0a20f');
    expect(rel.createdAt, '2026-12-20T18:50:00+08:00');
  });

  test('关联：只含两端引用与四个审计键', () {
    final rel = FeedbackToStory.fromJson(
      jsonDecode(_relationExample) as Map<String, dynamic>,
    );
    expect(
      rel.toJson().keys.toSet(),
      equals({
        'id',
        'feedback_id',
        'story_id',
        'created_by',
        'updated_by',
        'created_at',
        'updated_at',
      }),
    );
  });

  test('地图：规格示例解析并判得过', () {
    final map = _map();
    expect(map.id, '8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f');
    expect(map.journeys.length, 5);
    expect(map.journeys[2].parent, map.journeys[1].id);
    expect(map.placements.length, 3);
    expect(map.placements[1].journeyId, map.journeys[2].id);
    expect(map.createdAt, '2026-12-21T18:40:00+08:00');
    expect(map.validate(), isNull);
  });

  test('地图：只含内容键与四个审计键，旅程与落点不抄正文', () {
    final map = _map();
    expect(
      map.toJson().keys.toSet(),
      equals({
        'id',
        'journeys',
        'placements',
        'created_by',
        'updated_by',
        'created_at',
        'updated_at',
      }),
    );
    expect(
      map.journeys.first.toJson().keys.toSet(),
      equals({'id', 'label', 'parent'}),
    );
    expect(map.journeys.first.parent, isNull);
    expect(
      map.placements.first.toJson().keys.toSet(),
      equals({'story_id', 'journey_id'}),
    );
  });

  test('地图：地图 id 非法判不过', () {
    expect(_map(id: 'not-a-uuid').validate(), isNotNull);
  });

  test('地图：旅程位置 id 重复判不过', () {
    final base = _map();
    final journeys = [...base.journeys];
    journeys[1] = Journey(
      id: journeys[0].id,
      label: journeys[1].label,
      parent: journeys[1].parent,
    );
    expect(_map(journeys: journeys).validate(), isNotNull);
  });

  test('地图：parent 指向不存在的位置判不过', () {
    final base = _map();
    final journeys = [...base.journeys];
    journeys[2] = Journey(
      id: journeys[2].id,
      label: journeys[2].label,
      parent: 'f6a427c9-3590-4908-a7ae-16070646634a',
    );
    expect(_map(journeys: journeys).validate(), isNotNull);
  });

  test('地图：旅程层级成环判不过', () {
    final base = _map();
    final journeys = [...base.journeys];
    journeys[0] = Journey(
      id: journeys[0].id,
      label: journeys[0].label,
      parent: journeys[1].id,
    );
    journeys[1] = Journey(
      id: journeys[1].id,
      label: journeys[1].label,
      parent: journeys[0].id,
    );
    expect(_map(journeys: journeys).validate(), isNotNull);
  });

  test('地图：落点旅程不存在判不过', () {
    final base = _map();
    final placements = [...base.placements];
    placements[0] = Placement(
      storyId: placements[0].storyId,
      journeyId: 'missing',
    );
    expect(_map(placements: placements).validate(), isNotNull);
  });

  test('地图：同一故事出现多次判不过', () {
    final base = _map();
    final placements = [...base.placements];
    placements[1] = Placement(
      storyId: placements[0].storyId,
      journeyId: placements[1].journeyId,
    );
    expect(_map(placements: placements).validate(), isNotNull);
  });

  test('地图：落点故事 id 非法判不过', () {
    final base = _map();
    final placements = [...base.placements];
    placements[0] = Placement(
      storyId: 'not-a-uuid',
      journeyId: placements[0].journeyId,
    );
    expect(_map(placements: placements).validate(), isNotNull);
  });
}

StoryMap _map({
  String? id,
  List<Journey>? journeys,
  List<Placement>? placements,
}) {
  final base = StoryMap.fromJson(
    jsonDecode(_mapExample) as Map<String, dynamic>,
  );
  return StoryMap(
    id: id ?? base.id,
    journeys: journeys ?? base.journeys,
    placements: placements ?? base.placements,
    createdBy: base.createdBy,
    updatedBy: base.updatedBy,
    createdAt: base.createdAt,
    updatedAt: base.updatedAt,
  );
}
