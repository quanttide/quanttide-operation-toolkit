/**
 * 用户故事模型，规格见 quanttide-operation/docs/specification/users/story.md。
 *
 * 用户故事是把一条原始反馈提炼成「谁、要什么、为什么」三段，再附上能判过的
 * 验收条件的结构化叙述；它是加工品，不是原话，与反馈经 FeedbackToStory 关联。
 */

/** 三段式对象，缺一不算故事。 */
export interface StoryBody {
  /** 谁：要这个能力的角色。 */
  who: string;

  /** 什么：角色要拿到的能力，一句说清。 */
  what: string;

  /** 为什么：拿到之后换到什么；说不出来，说明这个故事还不该做。 */
  why: string;
}

/** 一条验收：给定前提，当触发，则应得到可判过或判不过的结果。 */
export interface Criterion {
  /** 给定：前提。 */
  given: string;

  /** 当：触发；没有触发环节的条件可省这一键。 */
  when?: string;

  /** 则应：可判过或判不过的结果。 */
  then: string;
}

/** 用户故事。 */
export interface Story {
  /** 故事的唯一标识（UUID），生成一次就不再改，名字换了它也不换。 */
  id: string;

  /** 故事的 slug，与文件名一致。 */
  name: string;

  /** 故事名，短名词短语，用在索引与故事地图的格子里。 */
  label: string;

  /** 三段式：谁、什么、为什么。 */
  story: StoryBody;

  /** 验收条件，一条一个场景。 */
  criteria: Criterion[];

  /** 建档的人（用户 UUID），由系统写入。 */
  created_by: string;

  /** 最后一次改动的人（用户 UUID），由系统写入。 */
  updated_by: string;

  /** 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  created_at: string;

  /** 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  updated_at: string;
}

/**
 * 按规格判一条故事是否成立。
 *
 * 覆盖规格里能落到数据上的两条要求：
 * - 三段缺一不算故事——who、what、why 都要在；
 * - 验收必须能判——至少一条验收，每条要有 given 与 then（when 可省）。
 *
 * 加工品、事实可回查这两条要求靠流程把住，数据判不了，故不在此处。
 *
 * @returns 通过时返回 `null`，否则返回中文原因。
 */
export function validateStory(story: Story): string | null {
  const segments: Array<[string, string]> = [
    ["谁（who）", story.story.who],
    ["什么（what）", story.story.what],
    ["为什么（why）", story.story.why],
  ];
  for (const [name, value] of segments) {
    if (!value) {
      return `用户故事缺少${name}`;
    }
  }

  if (story.criteria.length === 0) {
    return `用户故事至少要一条验收，当前 ${story.criteria.length} 条`;
  }
  for (let i = 0; i < story.criteria.length; i++) {
    const c = story.criteria[i];
    if (!c.given) {
      return `第 ${i + 1} 条验收缺少给定（given）`;
    }
    if (!c.then) {
      return `第 ${i + 1} 条验收缺少则应（then）`;
    }
  }
  return null;
}
