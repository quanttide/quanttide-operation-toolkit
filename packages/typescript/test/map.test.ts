import { describe, expect, it } from "vitest";

import { validateStoryMap, type StoryMap } from "../src/index.js";

// 取自规格 docs/specification/users/map.md 的示例。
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
}`;

function makeMap(): StoryMap {
  return JSON.parse(storyMapExample) as StoryMap;
}

describe("用户故事地图", () => {
  it("规格示例解析并判得过", () => {
    const map = makeMap();
    expect(map.id).toBe("8a4c2e6f-1b3d-4a5c-9e7f-2d4b6c8e0a1f");
    expect(map.journeys).toHaveLength(5);
    expect(map.journeys[2].parent).toBe(map.journeys[1].id);
    expect(map.placements).toHaveLength(3);
    expect(map.placements[1].journey_id).toBe(map.journeys[2].id);
    expect(map.created_at).toBe("2026-12-21T18:40:00+08:00");
    expect(validateStoryMap(map)).toBeNull();
  });

  it("只含内容键与四个审计键，旅程与落点不抄正文", () => {
    const map = makeMap();
    expect(Object.keys(map).sort()).toEqual(
      [
        "created_at",
        "created_by",
        "id",
        "journeys",
        "placements",
        "updated_at",
        "updated_by",
      ].sort(),
    );
    expect(Object.keys(map.journeys[0]).sort()).toEqual(
      ["id", "label", "parent"].sort(),
    );
    expect(map.journeys[0].parent).toBeNull();
    expect(Object.keys(map.placements[0]).sort()).toEqual(
      ["journey_id", "story_id"].sort(),
    );
  });

  it("地图 id 非法判不过", () => {
    const map = makeMap();
    map.id = "not-a-uuid";
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("旅程位置 id 重复判不过", () => {
    const map = makeMap();
    map.journeys[1].id = map.journeys[0].id;
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("parent 指向不存在的位置判不过", () => {
    const map = makeMap();
    map.journeys[2].parent = "f6a427c9-3590-4908-a7ae-16070646634a";
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("旅程层级成环判不过", () => {
    const map = makeMap();
    map.journeys[0].parent = map.journeys[1].id;
    map.journeys[1].parent = map.journeys[0].id;
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("落点旅程不存在判不过", () => {
    const map = makeMap();
    map.placements[0].journey_id = "missing";
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("同一故事出现多次判不过", () => {
    const map = makeMap();
    map.placements[1].story_id = map.placements[0].story_id;
    expect(validateStoryMap(map)).not.toBeNull();
  });

  it("落点故事 id 非法判不过", () => {
    const map = makeMap();
    map.placements[0].story_id = "not-a-uuid";
    expect(validateStoryMap(map)).not.toBeNull();
  });
});
