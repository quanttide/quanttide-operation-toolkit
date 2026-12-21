# quanttide-operation-toolkit

量潮产品运营标准库 — 产品运营领域的共享库与标准库（独立仓库，挂载于 quanttide-operation/packages）。

## 概述

承载产品运营领域的纯逻辑与共享能力，按语言拆分为独立包：

| 包 | 语言 | 包名 | 说明 |
|---|---|---|---|
| [`packages/python`](packages/python) | Python | `quanttide-operation` | 产品运营 Python 包 |
| [`packages/rust`](packages/rust) | Rust | `quanttide-operation` | 产品运营 Rust 库 |
| [`packages/typescript`](packages/typescript) | TypeScript | `quanttide-operation` | 产品运营 TypeScript 包 |
| [`packages/dart`](packages/dart) | Dart | `quanttide_operation` | 产品运营 Dart 包 |
| [`packages/go`](packages/go) | Go | `quanttide_operation` | 产品运营 Go 包 |

新增语言包时在 `packages/{语言}/` 下独立发布，互不依赖。

**实现状态**：Go、TypeScript、Rust、Dart、Python 五个包均已按 `docs/specification` v0.1.3 实现「反馈」（内容属性 id、content，审计属性 created_by、updated_by、created_at、updated_at）、「用户故事」（id、name、label、story.who/what/why、criteria.given/when/then，加同样四个审计属性）、「反馈—用户故事关联」（`FeedbackToStory`：id、feedback_id、story_id，加同样四个审计属性；多对多，关系不写进两端）与「用户故事地图」（`StoryMap`：id、journeys[{id,label,parent}]、placements[{story_id,journey_id}]，加同样四个审计属性；横轴为旅程、纵轴为优先级）模型与对应校验。

## 项目结构

```
quanttide-operation-toolkit/
├── .github/workflows/    # 各语言发布工作流（release-{语言}.yml）
├── packages/
│   ├── python/           # Python 包（quanttide-operation）
│   ├── rust/             # Rust 库（quanttide-operation）
│   ├── typescript/       # TypeScript 包（quanttide-operation）
│   ├── dart/             # Dart 包（quanttide_operation）
│   └── go/               # Go 包（quanttide_operation）
├── AGENTS.md
├── CHANGELOG.md
└── README.md
```

## 发布自动化

一个语言包一个发布工作流，推 `{语言}/vX.Y.Z` 标签触发：先校验标签、清单版本与 CHANGELOG 三者一致，再跑语言检查与打包预检，然后发布到对应仓库，最后在仓库里补一条 GitHub Release（自动生成变更说明，`-alpha.` / `-beta.` / `-rc.` 标预发布）。

| 工作流 | 标签 | 发布目标 |
|---|---|---|
| [`release-python.yml`](.github/workflows/release-python.yml) | `python/vX.Y.Z` | PyPI |
| [`release-rust.yml`](.github/workflows/release-rust.yml) | `rust/vX.Y.Z` | crates.io |
| [`release-typescript.yml`](.github/workflows/release-typescript.yml) | `typescript/vX.Y.Z` | npm |
| [`release-dart.yml`](.github/workflows/release-dart.yml) | `dart/vX.Y.Z` | pub.dev |
| [`release-go.yml`](.github/workflows/release-go.yml) | `go/vX.Y.Z` | 生成模块别名标签 `packages/go/vX.Y.Z` |

发版前把包内 CHANGELOG 的 `[Unreleased]` 落成 `## [X.Y.Z]`，并同步清单版本。也可在 Actions 页面手动派发，指定标签重跑。

工作流只管「发布前验证 + 发布」，不在 push/PR 上单独跑 CI；需要 PR 门禁时，给对应工作流加 `pull_request` 路径触发即可。
