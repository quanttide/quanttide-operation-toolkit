package quanttide_operation_test

import (
	"encoding/json"
	"testing"

	quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"
)

// relationExample 取自规格 docs/specification/users/relation.md 的示例。
const relationExample = `{
  "id": "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10",
  "feedback_id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "story_id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T18:50:00+08:00",
  "updated_at": "2026-12-20T18:50:00+08:00"
}`

func TestFeedbackToStoryFromSpecExample(t *testing.T) {
	var rel quanttide_operation.FeedbackToStory
	if err := json.Unmarshal([]byte(relationExample), &rel); err != nil {
		t.Fatalf("关联示例解析失败：%v", err)
	}
	if rel.ID != "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10" {
		t.Fatalf("id 不符：%s", rel.ID)
	}
	if rel.FeedbackID != "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8" {
		t.Fatalf("feedback_id 不符：%s", rel.FeedbackID)
	}
	if rel.StoryID != "81f857d4-99df-46c4-977f-16c6e4e0a20f" {
		t.Fatalf("story_id 不符：%s", rel.StoryID)
	}
	if rel.CreatedBy == "" || rel.UpdatedBy == "" || rel.CreatedAt == "" || rel.UpdatedAt == "" {
		t.Fatalf("审计属性解析不全：%+v", rel)
	}
}

// 关联只有两端引用与四个审计键，不复制原话或提炼结果。
func TestFeedbackToStoryShape(t *testing.T) {
	var rel quanttide_operation.FeedbackToStory
	if err := json.Unmarshal([]byte(relationExample), &rel); err != nil {
		t.Fatalf("关联示例解析失败：%v", err)
	}
	raw, err := json.Marshal(rel)
	if err != nil {
		t.Fatalf("关联编码失败：%v", err)
	}
	var fields map[string]any
	if err := json.Unmarshal(raw, &fields); err != nil {
		t.Fatalf("编码结果不是合法 JSON：%v", err)
	}

	if len(fields) != 7 {
		t.Fatalf("关联属性应为 7 个（两端引用 + 4 个审计），实际 %d 个：%v", len(fields), fields)
	}
	for _, key := range []string{"id", "feedback_id", "story_id", "created_by", "updated_by", "created_at", "updated_at"} {
		if _, ok := fields[key]; !ok {
			t.Fatalf("缺键 %s：%v", key, fields)
		}
	}
}
