/**
 * quanttide-operation — 产品运营工具箱（TypeScript 包）
 *
 * 产品运营领域的共享能力；领域模型就绪后在此按子领域分文件导出。
 */

/** 领域英文名。 */
export const DOMAIN = "product-operation";

/** 包版本（与 package.json 保持一致）。 */
export const VERSION = "0.1.3";

export * from "./feedback.js";
export * from "./map.js";
export * from "./relation.js";
export * from "./story.js";
