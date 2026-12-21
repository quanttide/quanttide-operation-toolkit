/**
 * 用户故事地图模型，规格见 quanttide-operation/docs/specification/users/map.md。
 *
 * 遵循 Jeff Patton 的 User Story Mapping 方法：横轴是用户旅程的位置，纵轴表达
 * 同一旅程位置下故事的优先级。地图只记位置，不抄故事正文；总结与交付切片不进地图。
 */

/** 地图上的一个用户旅程位置。 */
export interface Journey {
  /** 旅程位置的唯一标识（UUID），生成一次就不再改。 */
  id: string;

  /** 旅程位置名，短名词短语，一行读得完。 */
  label: string;

  /** 父旅程位置的 id；顶层位置为 null。 */
  parent: string | null;
}

/** 一条用户故事在地图上的落点。 */
export interface Placement {
  /** 指向已建档的用户故事（UUID）。 */
  story_id: string;

  /** 指向 journeys 中的一个旅程位置（UUID）。 */
  journey_id: string;
}

/** 用户故事地图：已建档用户故事按用户旅程位置排成的二维图。 */
export interface StoryMap {
  /** 地图的唯一标识（UUID），生成一次就不再改。 */
  id: string;

  /** 用户旅程骨架，定义横轴；同级位置按数组顺序排。 */
  journeys: Journey[];

  /** 故事落点，同时定义同一旅程位置下的纵轴顺序。 */
  placements: Placement[];

  /** 建档的人（用户 UUID），由系统写入。 */
  created_by: string;

  /** 最后一次改动的人（用户 UUID），由系统写入。 */
  updated_by: string;

  /** 建档时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  created_at: string;

  /** 最后一次改动时间（ISO 8601 日期时间，带时区偏移），由系统写入。 */
  updated_at: string;
}

const UUID_PATTERN =
  /^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/;

function isUuid(value: string): boolean {
  return UUID_PATTERN.test(value);
}

/**
 * 按规格判一张地图是否成立。
 *
 * 覆盖规格里能落到数据上的数据约束：UUID、旅程位置 id 唯一、parent 引用存在
 * 且层级不成环、落点引用存在的旅程位置、同一故事只占一个位置。
 * 故事是否已建档要对照故事库，本模型判不了，留给调用方。
 *
 * @returns 通过时返回 `null`，否则返回中文原因。
 */
export function validateStoryMap(storyMap: StoryMap): string | null {
  if (!isUuid(storyMap.id)) {
    return `地图 id 不是有效 UUID：${storyMap.id}`;
  }

  const journeysById = new Map<string, Journey>();
  for (let i = 0; i < storyMap.journeys.length; i++) {
    const journey = storyMap.journeys[i];
    if (!isUuid(journey.id)) {
      return `第 ${i + 1} 个旅程位置的 id 不是有效 UUID：${journey.id}`;
    }
    if (journeysById.has(journey.id)) {
      return `旅程位置 id 重复：${journey.id}`;
    }
    journeysById.set(journey.id, journey);
  }

  for (let i = 0; i < storyMap.journeys.length; i++) {
    const journey = storyMap.journeys[i];
    if (journey.parent !== null && !journeysById.has(journey.parent)) {
      return `第 ${i + 1} 个旅程位置的 parent 指向不存在的旅程位置：${journey.parent}`;
    }
  }

  for (const journey of storyMap.journeys) {
    const visited = new Set<string>([journey.id]);
    let parent: string | null = journey.parent;
    while (parent !== null) {
      if (visited.has(parent)) {
        return `旅程位置存在循环引用：${journey.id}`;
      }
      visited.add(parent);
      parent = journeysById.get(parent)?.parent ?? null;
    }
  }

  const storyIds = new Set<string>();
  for (let i = 0; i < storyMap.placements.length; i++) {
    const placement = storyMap.placements[i];
    if (!journeysById.has(placement.journey_id)) {
      return `第 ${i + 1} 个落点的 journey_id 指向不存在的旅程位置：${placement.journey_id}`;
    }
    if (!isUuid(placement.story_id)) {
      return `第 ${i + 1} 个落点的 story_id 不是有效 UUID：${placement.story_id}`;
    }
    if (storyIds.has(placement.story_id)) {
      return `同一故事在地图上出现多次：${placement.story_id}`;
    }
    storyIds.add(placement.story_id);
  }

  return null;
}
