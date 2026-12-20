/// 反馈模型，规格见 quanttide-operation/docs/specification/feedbacks。
///
/// 只有 `id` 与 `content` 两个属性——每多一个键，就多一处可以背离原话的地方。
/// 加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。
class Feedback {
  /// 构造反馈。
  const Feedback({required this.id, required this.content});

  /// 反馈的唯一标识（UUID），生成一次就不再改。
  final String id;

  /// 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
  final String content;

  /// 从 JSON 解析反馈。
  factory Feedback.fromJson(Map<String, dynamic> json) =>
      Feedback(id: json['id'] as String, content: json['content'] as String);

  /// 序列化为 JSON，只有 id、content 两个键。
  Map<String, dynamic> toJson() => {'id': id, 'content': content};
}
