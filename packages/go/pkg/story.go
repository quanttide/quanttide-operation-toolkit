// 用户故事模型，规格见 quanttide-operation/docs/specification/users/story.md。

package quanttide_operation

import "fmt"

// Story 用户故事：把一条原始反馈提炼成「谁、要什么、为什么」三段，再附上能判过的验收条件。
//
// 是加工品，不是原话；与反馈经 FeedbackToStory 关联。规格见 docs/specification/users/story.md。
type Story struct {
	// ID 故事的唯一标识（UUID），生成一次就不再改，名字换了它也不换。
	ID string `json:"id"`

	// Name 故事的 slug，与文件名一致。
	Name string `json:"name"`

	// Label 故事名，短名词短语，用在索引与故事地图的格子里。
	Label string `json:"label"`

	// Story 三段式：谁、什么、为什么。
	Story StoryBody `json:"story"`

	// Criteria 验收条件，一条一个场景。
	Criteria []Criterion `json:"criteria"`

	// CreatedBy 建档的人（用户 UUID），由系统写入。
	CreatedBy string `json:"created_by"`

	// UpdatedBy 最后一次改动的人（用户 UUID），由系统写入。
	UpdatedBy string `json:"updated_by"`

	// CreatedAt 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	CreatedAt string `json:"created_at"`

	// UpdatedAt 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	UpdatedAt string `json:"updated_at"`
}

// StoryBody 三段式对象，缺一不算故事。
type StoryBody struct {
	// Who 谁：要这个能力的角色。
	Who string `json:"who"`

	// What 什么：角色要拿到的能力，一句说清。
	What string `json:"what"`

	// Why 为什么：拿到之后换到什么；说不出来，说明这个故事还不该做。
	Why string `json:"why"`
}

// Criterion 一条验收：给定前提，当触发，则应得到可判过或判不过的结果。
type Criterion struct {
	// Given 给定：前提。
	Given string `json:"given"`

	// When 当：触发；没有触发环节的条件可省这一键。
	When string `json:"when,omitempty"`

	// Then 则应：可判过或判不过的结果。
	Then string `json:"then"`
}

// Validate 按规格判一条故事是否成立。
//
// 覆盖规格里能落到数据上的两条要求：
//   - 三段缺一不算故事——who、what、why 都要在；
//   - 验收必须能判——至少一条验收，每条要有 given 与 then（when 可省）。
//
// 加工品、事实可回查这两条要求靠流程把住，数据判不了，故不在此处。
func (s Story) Validate() error {
	for _, seg := range []struct {
		name  string
		value string
	}{
		{"谁（who）", s.Story.Who},
		{"什么（what）", s.Story.What},
		{"为什么（why）", s.Story.Why},
	} {
		if seg.value == "" {
			return fmt.Errorf("用户故事缺少%s", seg.name)
		}
	}

	if len(s.Criteria) == 0 {
		return fmt.Errorf("用户故事至少要一条验收，当前 %d 条", len(s.Criteria))
	}
	for i, c := range s.Criteria {
		if c.Given == "" {
			return fmt.Errorf("第 %d 条验收缺少给定（given）", i+1)
		}
		if c.Then == "" {
			return fmt.Errorf("第 %d 条验收缺少则应（then）", i+1)
		}
	}
	return nil
}
