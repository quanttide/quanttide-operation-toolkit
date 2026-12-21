// 用户故事地图模型，规格见 quanttide-operation/docs/specification/users/map.md。

package quanttide_operation

import (
	"fmt"
	"regexp"
)

var uuidPattern = regexp.MustCompile(`^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`)

func isUUID(value string) bool {
	return uuidPattern.MatchString(value)
}

// Journey 地图上的一个用户旅程位置。
type Journey struct {
	// ID 旅程位置的唯一标识（UUID），生成一次就不再改。
	ID string `json:"id"`

	// Label 旅程位置名，短名词短语，一行读得完。
	Label string `json:"label"`

	// Parent 父旅程位置的 ID；顶层位置为 null。
	Parent *string `json:"parent"`
}

// Placement 一条用户故事在地图上的落点。
type Placement struct {
	// StoryID 指向已建档的用户故事（UUID）。
	StoryID string `json:"story_id"`

	// JourneyID 指向 journeys 中的一个旅程位置（UUID）。
	JourneyID string `json:"journey_id"`
}

// StoryMap 用户故事地图：已建档用户故事按用户旅程位置排成的二维图。
type StoryMap struct {
	// ID 地图的唯一标识（UUID），生成一次就不再改。
	ID string `json:"id"`

	// Journeys 用户旅程骨架，定义横轴；同级位置按数组顺序排。
	Journeys []Journey `json:"journeys"`

	// Placements 故事落点，同时定义同一旅程位置下的纵轴顺序。
	Placements []Placement `json:"placements"`

	// CreatedBy 建档的人（用户 UUID），由系统写入。
	CreatedBy string `json:"created_by"`

	// UpdatedBy 最后一次改动的人（用户 UUID），由系统写入。
	UpdatedBy string `json:"updated_by"`

	// CreatedAt 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	CreatedAt string `json:"created_at"`

	// UpdatedAt 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	UpdatedAt string `json:"updated_at"`
}

// Validate 按规格判一张地图是否成立。
//
// 覆盖规格里能落到数据上的数据约束：UUID、旅程位置 id 唯一、parent 引用
// 存在且层级不成环、落点引用存在的旅程位置、同一故事只占一个位置。
// 故事是否已建档要对照故事库，本模型判不了，留给调用方。
func (m StoryMap) Validate() error {
	if !isUUID(m.ID) {
		return fmt.Errorf("地图 id 不是有效 UUID：%s", m.ID)
	}

	journeysByID := make(map[string]Journey, len(m.Journeys))
	for i, journey := range m.Journeys {
		if !isUUID(journey.ID) {
			return fmt.Errorf("第 %d 个旅程位置的 id 不是有效 UUID：%s", i+1, journey.ID)
		}
		if _, ok := journeysByID[journey.ID]; ok {
			return fmt.Errorf("旅程位置 id 重复：%s", journey.ID)
		}
		journeysByID[journey.ID] = journey
	}

	for i, journey := range m.Journeys {
		if journey.Parent == nil {
			continue
		}
		if _, ok := journeysByID[*journey.Parent]; !ok {
			return fmt.Errorf(
				"第 %d 个旅程位置的 parent 指向不存在的旅程位置：%s",
				i+1,
				*journey.Parent,
			)
		}
	}

	for _, journey := range m.Journeys {
		visited := map[string]bool{journey.ID: true}
		for parent := journey.Parent; parent != nil; {
			id := *parent
			if visited[id] {
				return fmt.Errorf("旅程位置存在循环引用：%s", journey.ID)
			}
			visited[id] = true
			parent = journeysByID[id].Parent
		}
	}

	storyIDs := make(map[string]bool, len(m.Placements))
	for i, placement := range m.Placements {
		if _, ok := journeysByID[placement.JourneyID]; !ok {
			return fmt.Errorf(
				"第 %d 个落点的 journey_id 指向不存在的旅程位置：%s",
				i+1,
				placement.JourneyID,
			)
		}
		if !isUUID(placement.StoryID) {
			return fmt.Errorf(
				"第 %d 个落点的 story_id 不是有效 UUID：%s",
				i+1,
				placement.StoryID,
			)
		}
		if storyIDs[placement.StoryID] {
			return fmt.Errorf("同一故事在地图上出现多次：%s", placement.StoryID)
		}
		storyIDs[placement.StoryID] = true
	}

	return nil
}
