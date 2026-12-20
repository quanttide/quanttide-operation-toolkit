/**
 * 反馈—用户故事关联模型，规格见 quanttide-operation/docs/specification/users/relation.md。
 *
 * 关系不写进两端：反馈不加 story_id，故事不加 feedback_id。
 * 多对多——一条反馈可以支撑多条故事，一条故事也可以由多条反馈支撑。
 * 同一组 feedback_id 与 story_id 只存一条记录。
 */

/** 反馈与用户故事之间的一条关联记录。 */
export interface FeedbackToStory {
  /** 关联记录的唯一标识（UUID），生成一次就不再改。 */
  id: string;

  /** 指向反馈（UUID）。 */
  feedback_id: string;

  /** 指向用户故事（UUID）。 */
  story_id: string;

  /** 建立关联的人（用户 UUID），由系统写入。 */
  created_by: string;

  /** 最后一次改动关联的人（用户 UUID），由系统写入。 */
  updated_by: string;

  /** 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  created_at: string;

  /** 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  updated_at: string;
}
