import { describe, expect, it } from "vitest";

import { validateStory, type Story } from "../src/index.js";

// 取自规格 docs/specification/users/story.md 的示例。
const storyExample = `{
  "id": "81f857d4-99df-46c4-977f-16c6e4e0a20f",
  "name": "new-course-diagnosis",
  "label": "新课衔接诊断",
  "story": {
    "who": "课程负责人",
    "what": "在衔接关系未定时，让 AI 基于已有课程数据诊断新课的衔接断层",
    "why": "不必先想清衔接蓝图，就能判断新课该补什么"
  },
  "criteria": [
    {
      "given": "课程云里已有「AI 编程」「生产实习」两门课",
      "when": "我说要上线软件工程课、还没想好衔接",
      "then": "报出软件工程课与「AI 编程」或「生产实习」之间至少一处衔接断层，断层指某个软件工程规范概念在旧课没教、新课也没接上"
    }
  ],
  "created_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "updated_by": "f6a427c9-3590-4908-a7ae-16070646634a",
  "created_at": "2026-12-20T17:05:00+08:00",
  "updated_at": "2026-12-20T18:40:00+08:00"
}`;

const body = { who: "课程负责人", what: "诊断断层", why: "省去蓝图" };

function makeStory(overrides: Partial<Story> = {}): Story {
  return {
    id: "id",
    name: "name",
    label: "label",
    story: { ...body },
    criteria: [{ given: "已有旧课", then: "报出断层" }],
    created_by: "f6a427c9-3590-4908-a7ae-16070646634a",
    updated_by: "f6a427c9-3590-4908-a7ae-16070646634a",
    created_at: "2026-12-20T17:05:00+08:00",
    updated_at: "2026-12-20T18:40:00+08:00",
    ...overrides,
  };
}

describe("用户故事", () => {
  it("规格示例判得过", () => {
    const s = JSON.parse(storyExample) as Story;
    expect(s.name).toBe("new-course-diagnosis");
    expect(s.criteria).toHaveLength(1);
    expect(s.criteria[0].when).toBeDefined();
    expect(s.created_by).toBe("f6a427c9-3590-4908-a7ae-16070646634a");
    expect(s.created_at).toBe("2026-12-20T17:05:00+08:00");
    expect(validateStory(s)).toBeNull();
  });

  it("没有触发环节（when）的验收可省并可判", () => {
    expect(validateStory(makeStory())).toBeNull();
  });

  it("三段缺一判不过", () => {
    expect(validateStory(makeStory({ story: { who: "", what: body.what, why: body.why } }))).not.toBeNull();
    expect(validateStory(makeStory({ story: { who: body.who, what: "", why: body.why } }))).not.toBeNull();
    expect(validateStory(makeStory({ story: { who: body.who, what: body.what, why: "" } }))).not.toBeNull();
  });

  it("无验收判不过", () => {
    expect(validateStory(makeStory({ criteria: [] }))).not.toBeNull();
  });

  it("验收缺给定或则应判不过", () => {
    expect(validateStory(makeStory({ criteria: [{ given: "", then: "报出断层" }] }))).not.toBeNull();
    expect(validateStory(makeStory({ criteria: [{ given: "已有旧课", then: "" }] }))).not.toBeNull();
  });
});
