# quanttide-operation Go 包

产品运营标准库（Go 包）——产品运营领域的共享能力。

## 安装

```bash
go get github.com/quanttide/quanttide-operation-toolkit/packages/go@v0.1.2
```

## 使用

```go
import quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"

fmt.Println(quanttide_operation.Domain, quanttide_operation.Version)

// 反馈、用户故事与用户故事地图按 quanttide-operation 的规格（docs/specification）建模，JSON 键与规格一致。
var story quanttide_operation.Story
if err := json.Unmarshal(raw, &story); err != nil {
	log.Fatal(err)
}
if err := story.Validate(); err != nil {
	log.Fatal(err)
}
```

- `Feedback`（反馈）：内容属性 `id`、`content`，存原话，不设加工属性；`created_by`、`updated_by`、`created_at`、`updated_at` 为系统写入的审计属性，不进内容。
- `Story`（用户故事）：`id`、`name`、`label`、`story.{who,what,why}`、`criteria[{given,when,then}]`，加同样四个审计属性；`Validate` 判「三段缺一不算故事」「验收必须能判」（至少一条验收，每条要有 `given` 与 `then`，`when` 可省）。
- `FeedbackToStory`（反馈—用户故事关联）：`id`、`feedback_id`、`story_id` 加四个审计属性。多对多，关系不写进两端，同一对只连一次。
- `StoryMap`（用户故事地图）：遵循 Jeff Patton 的 User Story Mapping 方法，`id`、`journeys[{id,label,parent}]`、`placements[{story_id,journey_id}]` 加四个审计属性；`Validate` 判 UUID、旅程位置唯一与父子引用、层级不成环、落点引用存在、同一故事只占一个位置。

## 开发

```bash
go test ./...
go vet ./...
```

## 许可

[Apache 2.0](../../LICENSE)
