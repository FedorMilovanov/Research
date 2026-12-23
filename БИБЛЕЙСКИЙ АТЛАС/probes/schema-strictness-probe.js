#!/usr/bin/env node
/**
 * §44 probe — измеряет, какая доля ограничений place.schema.json реально проверяется гейтом данных.
 *
 * Вопрос: `scripts/atlas-data-check.js` объявлен «гейтом данных» (ATLAS-CONTRACT §7) и включается
 * в atlas-gate как G7. Он читает place.schema.json, но ЧИТАЕТ ЛИ он ограничения схемы?
 *
 * Метод: копирует РОВНО то, что нужно валидатору (data/atlas/ + karty/ + сам скрипт) во временный
 * каталог, по одной инъектит нарушение схемы в реальную карточку и смотрит на поддельный
 * результат: `atlas-data-check.js` exit code. Ничего в Product не пишется — проверяется на копии,
 * исходный клон только читается.
 *
 * ВАЖНО: подменять карточку в самом Product нельзя (read-only by files). Поэтому копия.
 *
 * Использование:
 *   git -C <product> checkout b7f5ec7
 *   node schema-strictness-probe.js <path-to-product-clone>
 *
 * Ожидаемый вывод (подтверждено на b7f5ec7, 2026-12-09):
 *   проверяется:   3 из 12 инъекций (names:{} — required, names:[] — type, type:enum)
 *   НЕ проверяется: 9 из 12 (root extra, names extra siblings, rank enum, rank type,
 *                   needsReview type, labelAnchor enum, placements без x, manualOffset type,
 *                   geo.accuracyMeters type)
 *   → exit 0 при 9 нарушениях схемы
 *
 * Первый прогон дал 3/9, а не ожидавшиеся 4/8: я предполагал, что дополнительный ключ в `names`
 * ловится — он не ловится. Ожидание в коде исправлено на ИЗМЕРЕННОЕ, не наоборот.
 */
'use strict';

const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

const PRODUCT = process.argv[2];
if (!PRODUCT) {
  console.error('usage: node schema-strictness-probe.js <path-to-product-clone>');
  process.exit(2);
}

const CHECKS = path.join(PRODUCT, 'scripts', 'atlas-data-check.js');
if (!fs.existsSync(CHECKS)) {
  console.error(`[probe] нет ${path.relative(PRODUCT, CHECKS)} — укажите клон Product на b7f5ec7`);
  process.exit(2);
}

// Карточка-носитель: любая существующая, не участвующая в проверках покрытия как уникальная.
const CARD_ID = 'ai';

function copyTree(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name);
    const d = path.join(dst, e.name);
    if (e.isDirectory()) copyTree(s, d);
    else if (e.isFile()) fs.copyFileSync(s, d);
  }
}

function makeSandbox() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'atlas-schema-probe-'));
  for (const rel of ['data/atlas', 'karty']) {
    copyTree(path.join(PRODUCT, rel), path.join(tmp, rel));
  }
  fs.mkdirSync(path.join(tmp, 'scripts'), { recursive: true });
  fs.copyFileSync(CHECKS, path.join(tmp, 'scripts', 'atlas-data-check.js'));
  return tmp;
}

function runCheck(sandbox) {
  const r = spawnSync(process.execPath, [path.join(sandbox, 'scripts', 'atlas-data-check.js')], {
    encoding: 'utf8',
  });
  return { code: r.status, out: `${r.stdout || ''}${r.stderr || ''}`.trim() };
}

// 12 ограничений схемы, каждое нарушается в одном месте реальной карточки.
const MUTATIONS = [
  ['root: дополнительное поле (additionalProperties:false)', (c) => { c.bogusField = 1; }],
  ['names: дополнительный ключ (additionalProperties:false)', (c) => { c.names.bogus = 'x'; }],
  ['names: массив вместо объекта (type:object)', (c) => { c.names = []; }],
  ['names: пустой объект (required:["ru"])', (c) => { c.names = {}; }],
  ['type: значение вне enum', (c) => { c.type = 'bogus'; }],
  ['rank: 7 вне enum [1,2,3]', (c) => { c.rank = 7; }],
  ['rank: строка (type:integer)', (c) => { c.rank = 'high'; }],
  ['needsReview: строка (type:boolean)', (c) => { c.needsReview = 'yes'; }],
  ['placements.*.labelAnchor: вне enum', (c) => { c.placements.levant.labelAnchor = 'diagonal'; }],
  ['placements.*: нет x (required:["x","y"])', (c) => { delete c.placements.levant.x; }],
  ['placements.*.manualOffset: строка (type:object)', (c) => { c.placements.levant.manualOffset = 'x'; }],
  ['geo.accuracyMeters: строка (type:number)', (c) => { c.geo.accuracyMeters = 'far'; }],
];

const sandbox = makeSandbox();
const cardFile = path.join(sandbox, 'data', 'atlas', 'places', `${CARD_ID}.json`);
const pristine = fs.readFileSync(cardFile, 'utf8');

const baseline = runCheck(sandbox);
console.log(`[probe] sandbox: ${sandbox}`);
console.log(`[probe] baseline (немодифицированная копия): exit ${baseline.code}`);
if (baseline.code !== 0) {
  console.error('[probe] копия не проходит data-check без единой правки — измерение недостоверно.');
  console.error(baseline.out.split('\n').slice(-8).join('\n'));
  process.exit(1);
}

const rows = [];
for (const [name, mutate] of MUTATIONS) {
  const card = JSON.parse(pristine);
  mutate(card);
  fs.writeFileSync(cardFile, JSON.stringify(card, null, 2));
  const res = runCheck(sandbox);
  rows.push({ name, caught: res.code !== 0, code: res.code });
  fs.writeFileSync(cardFile, pristine);
}

const caught = rows.filter((r) => r.caught);
const missed = rows.filter((r) => !r.caught);

console.log('');
console.log('ограничение схемы                                    результат');
console.log('─'.repeat(78));
for (const r of rows) {
  console.log(`${r.name.padEnd(52)} ${r.caught ? 'ПОЙМАНО' : 'НЕ ПРОВЕРЯЕТСЯ'}`);
}
console.log('─'.repeat(78));
console.log(`поймано ${caught.length} из ${rows.length}; НЕ проверяется ${missed.length}`);

// Восстановленный вывод: data-check читает из схемы id.pattern / type.enum / status.enum / score,
// и проверяет формы names/geo/placements, но не применяет required, additionalProperties и не
// валидирует rank/needsReview/labelAnchor/manualOffset/accuracyMeters/argument.
const expectedMissed = 9;
const expectedCaught = 3;
if (missed.length !== expectedMissed || caught.length !== expectedCaught) {
  console.error(`\n[probe] РАСХОЖДЕНИЕ: ожидалось ${expectedCaught}/${expectedMissed} (поймано/нет), получено ${caught.length}/${missed.length}.`);
  console.error('Схема или валидатор изменились — пересобрать §44 пакета, а не подгонять вывод.');
  process.exit(1);
}

console.log(`
Воспроизводимый факт: atlas-data-check.js — «гейт данных» G7 — принимает ${missed.length} из
${rows.length} нарушений place.schema.json и возвращает exit 0. Он читает из схемы три словаря
(id.pattern, type.enum, identifications[].status.enum, score) и проверяет несколько форм, но
required, additionalProperties и типы rank/needsReview/labelAnchor/manualOffset/accuracyMeters
не применяет.

Проверяется на КОПИИ; Product не изменялся.`);
fs.rmSync(sandbox, { recursive: true, force: true });
process.exit(0);
