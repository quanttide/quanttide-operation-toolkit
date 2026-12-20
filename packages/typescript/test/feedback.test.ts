import { describe, expect, it } from "vitest";

import type { Feedback } from "../src/index.js";

// 取自规格 docs/specification/users/feedback.md 的示例。
const feedbackExample = `{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。",
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:12:00+08:00",
  "updated_at": "2026-12-20T18:45:00+08:00"
}`;

describe("反馈", () => {
  it("规格示例解析后 id 与 content 都在", () => {
    const f = JSON.parse(feedbackExample) as Feedback;
    expect(f.id).toBe("3625a3c5-c54c-40ad-af9f-501a3f8b2dd8");
    expect(f.content.length).toBeGreaterThan(0);
  });

  it("规格示例解析后四个审计属性都在", () => {
    const f = JSON.parse(feedbackExample) as Feedback;
    expect(f.created_by).toBe("f6a427c9-3590-4908-a7ae-16070646634a");
    expect(f.updated_by).toBe("f6a427c9-3590-4908-a7ae-16070646634a");
    expect(f.created_at).toBe("2026-12-20T17:12:00+08:00");
    expect(f.updated_at).toBe("2026-12-20T18:45:00+08:00");
  });

  it("内容属性只有 id、content 两个，另有四个审计键", () => {
    const keys = Object.keys(JSON.parse(feedbackExample) as Feedback).sort();
    expect(keys).toEqual([
      "content",
      "created_at",
      "created_by",
      "id",
      "updated_at",
      "updated_by",
    ]);
  });
});
