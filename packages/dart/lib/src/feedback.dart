/// 反馈模型，规格见 quanttide-operation/docs/specification/users/feedback.md。
///
/// 内容属性只有 `id` 与 `content` 两个——内容每多一个键，就多一处可以背离原话的地方。
/// 四个审计属性只记谁在什么时候动过，不进内容。
/// 加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。
class Feedback {
  /// 构造反馈。
  const Feedback({
    required this.id,
    required this.content,
    required this.createdBy,
    required this.updatedBy,
    required this.createdAt,
    required this.updatedAt,
  });

  /// 反馈的唯一标识（UUID），生成一次就不再改。
  final String id;

  /// 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
  final String content;

  /// 建档的人（用户 UUID），由系统写入。
  final String createdBy;

  /// 最后一次改动的人（用户 UUID），由系统写入。
  final String updatedBy;

  /// 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String createdAt;

  /// 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
  final String updatedAt;

  /// 从 JSON 解析反馈。
  factory Feedback.fromJson(Map<String, dynamic> json) => Feedback(
    id: json['id'] as String,
    content: json['content'] as String,
    createdBy: json['created_by'] as String,
    updatedBy: json['updated_by'] as String,
    createdAt: json['created_at'] as String,
    updatedAt: json['updated_at'] as String,
  );

  /// 序列化为 JSON：内容键 id、content，加四个审计键。
  Map<String, dynamic> toJson() => {
    'id': id,
    'content': content,
    'created_by': createdBy,
    'updated_by': updatedBy,
    'created_at': createdAt,
    'updated_at': updatedAt,
  };
}
