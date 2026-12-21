/// 用户故事地图模型，规格见 quanttide-operation/docs/specification/users/map.md。
///
/// 遵循 Jeff Patton 的 User Story Mapping 方法：横轴是用户旅程的位置，纵轴表达
/// 同一旅程位置下故事的优先级。地图只记位置，不抄故事正文；总结与交付切片不进地图。

final RegExp _uuidPattern = RegExp(
  r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$',
);

bool _isUuid(String value) => _uuidPattern.hasMatch(value);

/// 地图上的一个用户旅程位置。
class Journey {
  /// 构造旅程位置。
  const Journey({required this.id, required this.label, this.parent});

  /// 旅程位置的唯一标识（UUID），生成一次就不再改。
  final String id;

  /// 旅程位置名，短名词短语，一行读得完。
  final String label;

  /// 父旅程位置的 id；顶层位置为 null。
  final String? parent;

  /// 从 JSON 解析旅程位置。
  factory Journey.fromJson(Map<String, dynamic> json) => Journey(
    id: json['id'] as String,
    label: json['label'] as String,
    parent: json['parent'] as String?,
  );

  /// 序列化为 JSON；顶层位置的 parent 写 null。
  Map<String, dynamic> toJson() => {'id': id, 'label': label, 'parent': parent};
}

/// 一条用户故事在地图上的落点。
class Placement {
  /// 构造落点。
  const Placement({required this.storyId, required this.journeyId});

  /// 指向已建档的用户故事（UUID）。
  final String storyId;

  /// 指向 journeys 中的一个旅程位置（UUID）。
  final String journeyId;

  /// 从 JSON 解析落点。
  factory Placement.fromJson(Map<String, dynamic> json) => Placement(
    storyId: json['story_id'] as String,
    journeyId: json['journey_id'] as String,
  );

  /// 序列化为 JSON。
  Map<String, dynamic> toJson() => {
    'story_id': storyId,
    'journey_id': journeyId,
  };
}

/// 用户故事地图：已建档用户故事按用户旅程位置排成的二维图。
class StoryMap {
  /// 构造用户故事地图。
  const StoryMap({
    required this.id,
    required this.journeys,
    required this.placements,
    required this.createdBy,
    required this.updatedBy,
    required this.createdAt,
    required this.updatedAt,
  });

  /// 地图的唯一标识（UUID），生成一次就不再改。
  final String id;

  /// 用户旅程骨架，定义横轴；同级位置按数组顺序排。
  final List<Journey> journeys;

  /// 故事落点，同时定义同一旅程位置下的纵轴顺序。
  final List<Placement> placements;

  /// 建档的人（用户 UUID），由系统写入。
  final String createdBy;

  /// 最后一次改动的人（用户 UUID），由系统写入。
  final String updatedBy;

  /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String createdAt;

  /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String updatedAt;

  /// 从 JSON 解析用户故事地图。
  factory StoryMap.fromJson(Map<String, dynamic> json) => StoryMap(
    id: json['id'] as String,
    journeys: (json['journeys'] as List<dynamic>)
        .map((e) => Journey.fromJson(e as Map<String, dynamic>))
        .toList(),
    placements: (json['placements'] as List<dynamic>)
        .map((e) => Placement.fromJson(e as Map<String, dynamic>))
        .toList(),
    createdBy: json['created_by'] as String,
    updatedBy: json['updated_by'] as String,
    createdAt: json['created_at'] as String,
    updatedAt: json['updated_at'] as String,
  );

  /// 序列化为 JSON。
  Map<String, dynamic> toJson() => {
    'id': id,
    'journeys': journeys.map((j) => j.toJson()).toList(),
    'placements': placements.map((p) => p.toJson()).toList(),
    'created_by': createdBy,
    'updated_by': updatedBy,
    'created_at': createdAt,
    'updated_at': updatedAt,
  };

  /// 按规格判一张地图是否成立。
  ///
  /// 覆盖规格里能落到数据上的数据约束：UUID、旅程位置 id 唯一、parent 引用
  /// 存在且层级不成环、落点引用存在的旅程位置、同一故事只占一个位置。
  /// 故事是否已建档要对照故事库，本模型判不了，留给调用方。
  ///
  /// 返回 null 表示通过，否则返回中文原因。
  String? validate() {
    if (!_isUuid(id)) {
      return '地图 id 不是有效 UUID：$id';
    }

    final journeysById = <String, Journey>{};
    for (var i = 0; i < journeys.length; i++) {
      final journey = journeys[i];
      if (!_isUuid(journey.id)) {
        return '第 ${i + 1} 个旅程位置的 id 不是有效 UUID：${journey.id}';
      }
      if (journeysById.containsKey(journey.id)) {
        return '旅程位置 id 重复：${journey.id}';
      }
      journeysById[journey.id] = journey;
    }

    for (var i = 0; i < journeys.length; i++) {
      final journey = journeys[i];
      if (journey.parent != null && !journeysById.containsKey(journey.parent)) {
        return '第 ${i + 1} 个旅程位置的 parent 指向不存在的旅程位置：${journey.parent}';
      }
    }

    for (final journey in journeys) {
      final visited = <String>{journey.id};
      var parent = journey.parent;
      while (parent != null) {
        if (!visited.add(parent)) {
          return '旅程位置存在循环引用：${journey.id}';
        }
        parent = journeysById[parent]?.parent;
      }
    }

    final storyIds = <String>{};
    for (var i = 0; i < placements.length; i++) {
      final placement = placements[i];
      if (!journeysById.containsKey(placement.journeyId)) {
        return '第 ${i + 1} 个落点的 journey_id 指向不存在的旅程位置：${placement.journeyId}';
      }
      if (!_isUuid(placement.storyId)) {
        return '第 ${i + 1} 个落点的 story_id 不是有效 UUID：${placement.storyId}';
      }
      if (!storyIds.add(placement.storyId)) {
        return '同一故事在地图上出现多次：${placement.storyId}';
      }
    }

    return null;
  }
}
