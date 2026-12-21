package quanttide_operation_test

import (
	"encoding/json"
	"testing"

	quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"
)

// storyMapExample 取自规格 docs/specification/users/map.md 的示例。
const storyMapExample = `{
  "id": "8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f",
  "journeys": [
    {
      "id": "b3c1d2e4-5f6a-4b7c-8d9e-0f1a2b3c4d5e",
      "label": "收录反馈",
      "parent": null
    },
    {
      "id": "c4d2e3f5-6a7b-4c8d-9e0f-1a2b3c4d5e6f",
      "label": "整理故事",
      "parent": null
    },
    {
      "id": "d5e3f4a6-7b8c-4d9e-8f0a-2b3c4d5e6f70",
      "label": "配对反馈",
      "parent": "c4d2e3f5-6a7b-4c8d-9e0f-1a2b3c4d5e6f"
    },
    {
      "id": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081",
      "label": "组织地图",
      "parent": null
    },
    {
      "id": "f7a5b6c8-9d0e-4f1a-8b2c-4d5e6f708192",
      "label": "看产品全貌",
      "parent": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081"
    }
  ],
  "placements": [
    {
      "story_id": "75dd638b-4cc7-489f-b7bf-bb99269665e8",
      "journey_id": "b3c1d2e4-5f6a-4b7c-8d9e-0f1a2b3c4d5e"
    },
    {
      "story_id": "04c960e3-139b-4b2e-94f8-64400e8af016",
      "journey_id": "d5e3f4a6-7b8c-4d9e-8f0a-2b3c4d5e6f70"
    },
    {
      "story_id": "1c9799de-0c60-4ae3-9f2e-fab537c82d73",
      "journey_id": "e6f4a5b7-8c9d-4e0f-9a1b-3c4d5e6f7081"
    }
  ],
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-21T18:40:00+08:00",
  "updated_at": "2026-12-21T18:40:00+08:00"
}`

func decodeStoryMap(t *testing.T) quanttide_operation.StoryMap {
	t.Helper()
	var m quanttide_operation.StoryMap
	if err := json.Unmarshal([]byte(storyMapExample), &m); err != nil {
		t.Fatalf("地图示例解析失败：%v", err)
	}
	return m
}

func TestStoryMapFromSpecExample(t *testing.T) {
	m := decodeStoryMap(t)
	if m.ID != "8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f" {
		t.Fatalf("id 不符：%s", m.ID)
	}
	if len(m.Journeys) != 5 {
		t.Fatalf("旅程位置应为 5 个，实际 %d 个", len(m.Journeys))
	}
	if m.Journeys[2].Parent == nil || *m.Journeys[2].Parent != m.Journeys[1].ID {
		t.Fatalf("父子关系解析不符：%+v", m.Journeys[2])
	}
	if len(m.Placements) != 3 {
		t.Fatalf("落点应为 3 个，实际 %d 个", len(m.Placements))
	}
	if m.Placements[1].JourneyID != m.Journeys[2].ID {
		t.Fatalf("落点旅程引用不符：%+v", m.Placements[1])
	}
	if m.CreatedAt != "2026-12-21T18:40:00+08:00" {
		t.Fatalf("审计属性解析不符：%+v", m)
	}
	if err := m.Validate(); err != nil {
		t.Fatalf("规格示例应判得过：%v", err)
	}
}

func TestStoryMapShape(t *testing.T) {
	m := decodeStoryMap(t)
	raw, err := json.Marshal(m)
	if err != nil {
		t.Fatalf("地图编码失败：%v", err)
	}
	var fields map[string]any
	if err := json.Unmarshal(raw, &fields); err != nil {
		t.Fatalf("编码结果不是合法 JSON：%v", err)
	}

	if len(fields) != 7 {
		t.Fatalf("地图属性应为 7 个（内容三键 + 4 个审计），实际 %d 个：%v", len(fields), fields)
	}
	for _, key := range []string{
		"id", "journeys", "placements",
		"created_by", "updated_by", "created_at", "updated_at",
	} {
		if _, ok := fields[key]; !ok {
			t.Fatalf("缺键 %s：%v", key, fields)
		}
	}

	journeys := fields["journeys"].([]any)
	firstJourney := journeys[0].(map[string]any)
	if len(firstJourney) != 3 {
		t.Fatalf("旅程位置应只有 id、label、parent 三键：%v", firstJourney)
	}
	if firstJourney["parent"] != nil {
		t.Fatalf("顶层旅程位置的 parent 应为 null：%v", firstJourney)
	}

	placements := fields["placements"].([]any)
	firstPlacement := placements[0].(map[string]any)
	if len(firstPlacement) != 2 {
		t.Fatalf("落点应只有 story_id、journey_id 两键：%v", firstPlacement)
	}
}

func TestStoryMapValidateRejects(t *testing.T) {
	cases := []struct {
		name   string
		mutate func(*quanttide_operation.StoryMap)
	}{
		{"地图 id 非法", func(m *quanttide_operation.StoryMap) {
			m.ID = "not-a-uuid"
		}},
		{"旅程位置 id 重复", func(m *quanttide_operation.StoryMap) {
			m.Journeys[1].ID = m.Journeys[0].ID
		}},
		{"parent 指向不存在的位置", func(m *quanttide_operation.StoryMap) {
			missing := "f6a427c9-3590-4908-a7ae-16070646634a"
			m.Journeys[2].Parent = &missing
		}},
		{"旅程层级成环", func(m *quanttide_operation.StoryMap) {
			m.Journeys[0].Parent = &m.Journeys[1].ID
			m.Journeys[1].Parent = &m.Journeys[0].ID
		}},
		{"落点旅程不存在", func(m *quanttide_operation.StoryMap) {
			m.Placements[0].JourneyID = "missing"
		}},
		{"同一故事出现多次", func(m *quanttide_operation.StoryMap) {
			m.Placements[1].StoryID = m.Placements[0].StoryID
		}},
		{"落点故事 id 非法", func(m *quanttide_operation.StoryMap) {
			m.Placements[0].StoryID = "not-a-uuid"
		}},
	}

	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			m := decodeStoryMap(t)
			c.mutate(&m)
			if err := m.Validate(); err == nil {
				t.Fatalf("%s：应当判不过", c.name)
			}
		})
	}
}
