package quanttide_operation_test

import (
	"encoding/json"
	"testing"

	quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"
)

// feedbackExample 取自规格 docs/specification/users/feedback.md 的示例。
const feedbackExample = `{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:12:00+08:00",
  "updated_at": "2026-12-20T18:45:00+08:00"
}`

func TestFeedbackFromSpecExample(t *testing.T) {
	var f quanttide_operation.Feedback
	if err := json.Unmarshal([]byte(feedbackExample), &f); err != nil {
		t.Fatalf("反馈示例解析失败：%v", err)
	}
	if f.ID != "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8" {
		t.Fatalf("id 不符：%s", f.ID)
	}
	if f.Content == "" {
		t.Fatal("content 为空")
	}
	if f.CreatedBy == "" || f.UpdatedBy == "" || f.CreatedAt == "" || f.UpdatedAt == "" {
		t.Fatalf("审计属性解析不全：%+v", f)
	}
}

// 内容属性只有 id、content 两个；审计四键只记谁在什么时候动过，不进内容。
func TestFeedbackHasTwoContentAttributes(t *testing.T) {
	var f quanttide_operation.Feedback
	if err := json.Unmarshal([]byte(feedbackExample), &f); err != nil {
		t.Fatalf("反馈示例解析失败：%v", err)
	}
	raw, err := json.Marshal(f)
	if err != nil {
		t.Fatalf("反馈编码失败：%v", err)
	}
	var fields map[string]any
	if err := json.Unmarshal(raw, &fields); err != nil {
		t.Fatalf("编码结果不是合法 JSON：%v", err)
	}

	contentKeys := 0
	for key := range fields {
		switch key {
		case "created_by", "updated_by", "created_at", "updated_at":
		default:
			contentKeys++
		}
	}
	if contentKeys != 2 {
		t.Fatalf("反馈内容属性应为 2 个，实际 %d 个：%v", contentKeys, fields)
	}
	if len(fields) != 6 {
		t.Fatalf("反馈属性应为 6 个（2 个内容 + 4 个审计），实际 %d 个：%v", len(fields), fields)
	}
}

func TestFeedbackKeepsOriginalContent(t *testing.T) {
	var f quanttide_operation.Feedback
	if err := json.Unmarshal([]byte(feedbackExample), &f); err != nil {
		t.Fatalf("反馈示例解析失败：%v", err)
	}
	raw, err := json.Marshal(f)
	if err != nil {
		t.Fatalf("反馈编码失败：%v", err)
	}
	var round quanttide_operation.Feedback
	if err := json.Unmarshal(raw, &round); err != nil {
		t.Fatalf("回读失败：%v", err)
	}
	if round.Content != f.Content {
		t.Fatalf("原话未经改动却被改写：%q / %q", f.Content, round.Content)
	}
}
