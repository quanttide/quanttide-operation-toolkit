/// 反馈—用户故事关联模型，规格见 quanttide-operation/docs/specification/users/relation.md。
///
/// 关系不写进两端：反馈不加 `story_id`，故事不加 `feedback_id`。
/// 多对多——一条反馈可以支撑多条故事，一条故事也可以由多条反馈支撑。
/// 同一组 `feedback_id` 与 `story_id` 只存一条记录。

/// 反馈与用户故事之间的一条关联记录。
class FeedbackToStory {
  /// 构造关联记录。
  const FeedbackToStory({
    required this.id,
    required this.feedbackId,
    required this.storyId,
    required this.createdBy,
    required this.updatedBy,
    required this.createdAt,
    required this.updatedAt,
  });

  /// 关联记录的唯一标识（UUID），生成一次就不再改。
  final String id;

  /// 指向反馈（UUID）。
  final String feedbackId;

  /// 指向用户故事（UUID）。
  final String storyId;

  /// 建立关联的人（用户 UUID），由系统写入。
  final String createdBy;

  /// 最后一次改动关联的人（用户 UUID），由系统写入。
  final String updatedBy;

  /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String createdAt;

  /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String updatedAt;

  /// 从 JSON 解析关联记录。
  factory FeedbackToStory.fromJson(Map<String, dynamic> json) =>
      FeedbackToStory(
        id: json['id'] as String,
        feedbackId: json['feedback_id'] as String,
        storyId: json['story_id'] as String,
        createdBy: json['created_by'] as String,
        updatedBy: json['updated_by'] as String,
        createdAt: json['created_at'] as String,
        updatedAt: json['updated_at'] as String,
      );

  /// 序列化为 JSON：两端引用加四个审计键。
  Map<String, dynamic> toJson() => {
    'id': id,
    'feedback_id': feedbackId,
    'story_id': storyId,
    'created_by': createdBy,
    'updated_by': updatedBy,
    'created_at': createdAt,
    'updated_at': updatedAt,
  };
}
