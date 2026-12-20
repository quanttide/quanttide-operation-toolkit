/// 用户故事模型，规格见 quanttide-operation/docs/specification/users/story.md。
///
/// 用户故事是把一条原始反馈提炼成「谁、要什么、为什么」三段，再附上能判过的
/// 验收条件的结构化叙述；它是加工品，不是原话，与反馈经 FeedbackToStory 关联。

/// 三段式对象，缺一不算故事。
class StoryBody {
  /// 构造三段式对象。
  const StoryBody({required this.who, required this.what, required this.why});

  /// 谁：要这个能力的角色。
  final String who;

  /// 什么：角色要拿到的能力，一句说清。
  final String what;

  /// 为什么：拿到之后换到什么；说不出来，说明这个故事还不该做。
  final String why;

  /// 从 JSON 解析。
  factory StoryBody.fromJson(Map<String, dynamic> json) => StoryBody(
    who: json['who'] as String,
    what: json['what'] as String,
    why: json['why'] as String,
  );

  /// 序列化为 JSON。
  Map<String, dynamic> toJson() => {'who': who, 'what': what, 'why': why};
}

/// 一条验收：给定前提，当触发，则应得到可判过或判不过的结果。
class Criterion {
  /// 构造一条验收。
  const Criterion({required this.given, this.when, required this.then});

  /// 给定：前提。
  final String given;

  /// 当：触发；没有触发环节的条件可省这一键。
  final String? when;

  /// 则应：可判过或判不过的结果。
  final String then;

  /// 从 JSON 解析。
  factory Criterion.fromJson(Map<String, dynamic> json) => Criterion(
    given: json['given'] as String,
    when: json['when'] as String?,
    then: json['then'] as String,
  );

  /// 序列化为 JSON；没有触发环节时不写 when。
  Map<String, dynamic> toJson() => {
    'given': given,
    if (when != null) 'when': when,
    'then': then,
  };
}

/// 用户故事。
class Story {
  /// 构造用户故事。
  const Story({
    required this.id,
    required this.name,
    required this.label,
    required this.story,
    required this.criteria,
    required this.createdBy,
    required this.updatedBy,
    required this.createdAt,
    required this.updatedAt,
  });

  /// 故事的唯一标识（UUID），生成一次就不再改，名字换了它也不换。
  final String id;

  /// 故事的 slug，与文件名一致。
  final String name;

  /// 故事名，短名词短语，用在索引与故事地图的格子里。
  final String label;

  /// 三段式：谁、什么、为什么。
  final StoryBody story;

  /// 验收条件，一条一个场景。
  final List<Criterion> criteria;

  /// 建档的人（用户 UUID），由系统写入。
  final String createdBy;

  /// 最后一次改动的人（用户 UUID），由系统写入。
  final String updatedBy;

  /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String createdAt;

  /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String updatedAt;

  /// 从 JSON 解析。
  factory Story.fromJson(Map<String, dynamic> json) => Story(
    id: json['id'] as String,
    name: json['name'] as String,
    label: json['label'] as String,
    story: StoryBody.fromJson(json['story'] as Map<String, dynamic>),
    criteria: (json['criteria'] as List<dynamic>)
        .map((e) => Criterion.fromJson(e as Map<String, dynamic>))
        .toList(),
    createdBy: json['created_by'] as String,
    updatedBy: json['updated_by'] as String,
    createdAt: json['created_at'] as String,
    updatedAt: json['updated_at'] as String,
  );

  /// 序列化为 JSON。
  Map<String, dynamic> toJson() => {
    'id': id,
    'name': name,
    'label': label,
    'story': story.toJson(),
    'criteria': criteria.map((c) => c.toJson()).toList(),
    'created_by': createdBy,
    'updated_by': updatedBy,
    'created_at': createdAt,
    'updated_at': updatedAt,
  };

  /// 按规格判一条故事是否成立。
  ///
  /// 覆盖规格里能落到数据上的两条要求：
  /// - 三段缺一不算故事——who、what、why 都要在；
  /// - 验收必须能判——至少一条验收，每条要有 given 与 then（when 可省）。
  ///
  /// 加工品、事实可回查这两条要求靠流程把住，数据判不了，故不在此处。
  ///
  /// 返回 null 表示通过，否则返回中文原因。
  String? validate() {
    final segments = <String, String>{
      '谁（who）': story.who,
      '什么（what）': story.what,
      '为什么（why）': story.why,
    };
    for (final entry in segments.entries) {
      if (entry.value.isEmpty) {
        return '用户故事缺少${entry.key}';
      }
    }

    if (criteria.isEmpty) {
      return '用户故事至少要一条验收，当前 ${criteria.length} 条';
    }
    for (var i = 0; i < criteria.length; i++) {
      final c = criteria[i];
      if (c.given.isEmpty) {
        return '第 ${i + 1} 条验收缺少给定（given）';
      }
      if (c.then.isEmpty) {
        return '第 ${i + 1} 条验收缺少则应（then）';
      }
    }
    return null;
  }
}
