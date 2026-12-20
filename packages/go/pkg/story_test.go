package quanttide_operation_test

import (
	"encoding/json"
	"testing"

	quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"
)

// storyExample 取自规格 docs/specification/users/story.md 的示例。
const storyExample = `{
  "id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "name": "new-course-diagnosis",
  "label": "新课衔接诊断",
  "story": {
    "who": "课程负责人",
    "what": "在衔接关系未定时，让 AI 基于已有课程数据诊断新课的衔接断层",
    "why": "不必先想清衔接蓝图，就能判断新课该补什么"
  },
  "criteria": [
    {
      "given": "课程云里已有「AI 编程」「生产实习」两门课",
      "when": "我说要上线软件工程课、还没想好衔接",
      "then": "报出软件工程课与「AI 编程」或「生产实习」之间至少一处衔接断层，断层指某个软件工程规范概念在旧课没教、新课也没接上"
    }
  ],
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:05:00+08:00",
  "updated_at": "2026-12-20T18:40:00+08:00"
}`

func TestStoryFromSpecExample(t *testing.T) {
	var s quanttide_operation.Story
	if err := json.Unmarshal([]byte(storyExample), &s); err != nil {
		t.Fatalf("故事示例解析失败：%v", err)
	}
	if s.Name != "new-course-diagnosis" {
		t.Fatalf("name 不符：%s", s.Name)
	}
	if s.Label != "新课衔接诊断" {
		t.Fatalf("label 不符：%s", s.Label)
	}
	if len(s.Criteria) != 1 || s.Criteria[0].When == "" {
		t.Fatalf("验收解析不符：%+v", s.Criteria)
	}
	if s.CreatedBy == "" || s.UpdatedBy == "" || s.CreatedAt == "" || s.UpdatedAt == "" {
		t.Fatalf("审计属性解析不全：%+v", s)
	}
	if err := s.Validate(); err != nil {
		t.Fatalf("规格示例应判得过：%v", err)
	}
}

// 分段字段缺省时，「当」这一键可省。
func TestCriterionWhenOptional(t *testing.T) {
	s := quanttide_operation.Story{
		Story: quanttide_operation.StoryBody{Who: "课程负责人", What: "诊断断层", Why: "省去蓝图"},
		Criteria: []quanttide_operation.Criterion{
			{Given: "已有旧课", Then: "报出断层"},
		},
	}
	if err := s.Validate(); err != nil {
		t.Fatalf("没有触发环节的验收应判得过：%v", err)
	}
}

func TestStoryValidateRejects(t *testing.T) {
	body := quanttide_operation.StoryBody{Who: "课程负责人", What: "诊断断层", Why: "省去蓝图"}
	criteria := []quanttide_operation.Criterion{{Given: "已有旧课", Then: "报出断层"}}

	cases := []struct {
		name  string
		story quanttide_operation.Story
	}{
		{"缺谁", quanttide_operation.Story{Story: quanttide_operation.StoryBody{What: body.What, Why: body.Why}, Criteria: criteria}},
		{"缺什么", quanttide_operation.Story{Story: quanttide_operation.StoryBody{Who: body.Who, Why: body.Why}, Criteria: criteria}},
		{"缺为什么", quanttide_operation.Story{Story: quanttide_operation.StoryBody{Who: body.Who, What: body.What}, Criteria: criteria}},
		{"无验收", quanttide_operation.Story{Story: body}},
		{"验收缺给定", quanttide_operation.Story{Story: body, Criteria: []quanttide_operation.Criterion{{Then: "报出断层"}}}},
		{"验收缺则应", quanttide_operation.Story{Story: body, Criteria: []quanttide_operation.Criterion{{Given: "已有旧课"}}}},
	}
	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			if err := c.story.Validate(); err == nil {
				t.Fatalf("%s：应当判不过", c.name)
			}
		})
	}
}
