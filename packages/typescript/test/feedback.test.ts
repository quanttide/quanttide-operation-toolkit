import { describe, expect, it } from "vitest";

import type { Feedback } from "../src/index.js";

// 取自规格 docs/specification/feedbacks 的示例。
const feedbackExample = `{
  "id": "3625a3c5-c54c-40ad-af9f-501a3f8b2dd8",
  "content": "在没有这个平台之前，我改动课程比较慢，也不知道要改成什么结构。有了这个平台之后，我就可以直接遵守这个平台的规则就可以了。而且有什么想法立刻就可以去改，不用担心会有误解。AI 也能够很好地学习和利用这个结构。"
}`;

describe("反馈", () => {
  it("规格示例解析后 id 与 content 都在", () => {
    const f = JSON.parse(feedbackExample) as Feedback;
    expect(f.id).toBe("3625a3c5-c54c-40ad-af9f-501a3f8b2dd8");
    expect(f.content.length).toBeGreaterThan(0);
  });

  it("只有 id、content 两个属性", () => {
    const keys = Object.keys(JSON.parse(feedbackExample) as Feedback).sort();
    expect(keys).toEqual(["content", "id"]);
  });
});
