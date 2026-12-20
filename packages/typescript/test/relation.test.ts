import { describe, expect, it } from "vitest";

import type { FeedbackToStory } from "../src/index.js";

// 取自规格 docs/specification/users/relation.md 的示例。
const relationExample = `{
  "id": "7d1c8a52-5c3f-4b1e-9a0d-2f6e3b9c4d10",
  "feedback_id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "story_id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T18:50:00+08:00",
  "updated_at": "2026-12-20T18:50:00+08:00"
}`;

describe("反馈—用户故事关联", () => {
  it("规格示例解析", () => {
    const rel = JSON.parse(relationExample) as FeedbackToStory;
    expect(rel.feedback_id).toBe("3625a3c5-c54c-40ad-af9f-501a3f8b2dd8");
    expect(rel.story_id).toBe("81f857d4-99df-46c4-977f-16c6e4e0a20f");
    expect(rel.created_at).toBe("2026-12-20T18:50:00+08:00");
  });

  it("只含两端引用与四个审计键", () => {
    const rel = JSON.parse(relationExample) as FeedbackToStory;
    expect(Object.keys(rel).sort()).toEqual(
      [
        "created_at",
        "created_by",
        "feedback_id",
        "id",
        "story_id",
        "updated_at",
        "updated_by",
      ].sort(),
    );
  });
});
