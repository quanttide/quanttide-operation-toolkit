// 反馈—用户故事关联模型，规格见 quanttide-operation/docs/specification/users/relation.md。

package quanttide_operation

// FeedbackToStory 反馈与用户故事之间的一条关联记录。
//
// 关系不写进两端：反馈不加 StoryID，故事不加 FeedbackID。
// 多对多——一条反馈可以支撑多条故事，一条故事也可以由多条反馈支撑。
// 同一组 FeedbackID 与 StoryID 只存一条记录。
type FeedbackToStory struct {
	// ID 关联记录的唯一标识（UUID），生成一次就不再改。
	ID string `json:"id"`

	// FeedbackID 指向反馈（UUID）。
	FeedbackID string `json:"feedback_id"`

	// StoryID 指向用户故事（UUID）。
	StoryID string `json:"story_id"`

	// CreatedBy 建立关联的人（用户 UUID），由系统写入。
	CreatedBy string `json:"created_by"`

	// UpdatedBy 最后一次改动关联的人（用户 UUID），由系统写入。
	UpdatedBy string `json:"updated_by"`

	// CreatedAt 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	CreatedAt string `json:"created_at"`

	// UpdatedAt 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	UpdatedAt string `json:"updated_at"`
}
