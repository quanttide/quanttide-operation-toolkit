// 反馈模型，规格见 quanttide-operation/docs/specification/users/feedback.md。

package quanttide_operation

// Feedback 反馈：创始人对一处软件体验的原始判断，未经加工。
//
// 内容属性只有 id 与 content 两个——内容每多一个键，就多一处可以背离原话的地方。
// 四个审计属性只记谁在什么时候动过，不进内容。
// 加工发生在故事侧：反馈侧只存原话，不做整理、不做归类、不做摘要。
// 反馈与故事经 FeedbackToStory 关联，多对多；关系不写进两端。
type Feedback struct {
	// ID 反馈的唯一标识（UUID），生成一次就不再改。
	ID string `json:"id"`

	// Content 原话本身，一字不改；多句原话之间用空行分隔，顺序保持原样。
	Content string `json:"content"`

	// CreatedBy 建档的人（用户 UUID），由系统写入。
	CreatedBy string `json:"created_by"`

	// UpdatedBy 最后一次改动的人（用户 UUID），由系统写入。
	UpdatedBy string `json:"updated_by"`

	// CreatedAt 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	CreatedAt string `json:"created_at"`

	// UpdatedAt 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。
	UpdatedAt string `json:"updated_at"`
}
