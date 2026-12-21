# quanttide_operation

产品运营标准库（Dart 包）——产品运营领域的共享能力。

## 安装

```yaml
dependencies:
  quanttide_operation: ^0.1.2
```

## 使用

```dart
import 'package:quanttide_operation/quanttide_operation.dart';

void main() {
  print('$domain v$version');
}
```

反馈、用户故事与用户故事地图按 `docs/specification` 建模，JSON 键与规格一致；反馈与用户故事多对多，用 `FeedbackToStory`（`id`、`feedback_id`、`story_id` 与四个审计属性）表示关联：

```dart
final story = Story.fromJson(jsonDecode(raw) as Map<String, dynamic>);
final storyMap = StoryMap.fromJson(jsonDecode(rawMap) as Map<String, dynamic>);

// 通过返回 null，否则返回中文原因
print(story.validate());
print(storyMap.validate());
```

- `StoryMap`（用户故事地图）：遵循 Jeff Patton 的 User Story Mapping 方法，`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 加四个审计属性；`validate` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用存在、同一故事只占一个位置。

## 开发

```bash
dart pub get
dart analyze lib/ test/
dart test
```

## 许可

[Apache 2.0](../../LICENSE)
