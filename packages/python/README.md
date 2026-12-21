# quanttide-operation

产品运营标准库（Python 包）——产品运营领域的共享能力。

## 安装

```bash
uv add quanttide-operation
```

## 使用

```python
from quanttide_operation import DOMAIN, __version__

print(DOMAIN, __version__)
```

反馈、用户故事与用户故事地图按 `docs/specification` 建模，JSON 键与规格一致：

```python
import json

from quanttide_operation import Feedback, Story, StoryMap

feedback = Feedback.from_dict(json.loads(raw_feedback))
story = Story.from_dict(json.loads(raw_story))
story_map = StoryMap.from_dict(json.loads(raw_map))

# 通过返回 None，否则返回中文原因
error = story.validate()
map_error = story_map.validate()
```

- `Feedback`（反馈）：内容属性 `id`、`content`，存原话，不设加工属性；`created_by`、`updated_by`、`created_at`、`updated_at` 为系统写入的审计属性，不进内容。
- `Story`（用户故事）：`id`、`name`、`label`、`story.{who,what,why}`、`criteria[{given,when,then}]`，加同样四个审计属性；`validate` 判「三段缺一不算故事」「验收必须能判」（至少一条验收，每条要有 `given` 与 `then`，`when` 可省）。
- `FeedbackToStory`（反馈—用户故事关联）：`id`、`feedback_id`、`story_id` 加四个审计属性。多对多，关系不写进两端，同一对只连一次。
- `StoryMap`（用户故事地图）：遵循 Jeff Patton 的 User Story Mapping 方法，`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 加四个审计属性；`validate` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用存在、同一故事只占一个位置。

## 开发

```bash
uv sync
uv run pytest
```

## 许可

[Apache 2.0](../../LICENSE)
