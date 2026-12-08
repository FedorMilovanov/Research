#!/usr/bin/env node
/**
 * §32 probe — проверяет гипотезу о порядке шагов в scripts/atlas-promote-places.js.
 *
 * Вопрос: применяется ли curatedConfirm.exceptions ДО idRenames, из-за чего lookup идёт по
 * кодировочному id (salem--гора-мория), а в exceptions лежит финальный (salem-moriah)?
 *
 * Метод: воспроизводит ТОЛЬКО шаг 3 (L974-988 Product b7f5ec7) в двух порядках и сравнивает.
 * Ничего не пишет. Product только читается.
 *
 * Использование:
 *   git -C <product> checkout b7f5ec7
 *   node curatedconfirm-order-probe.js <path-to-product-clone>
 *
 * Ожидаемый вывод (подтверждено на b7f5ec7):
 *   as-is:         salem-moriah reached=false, mount-sinai reached=false
 *   renamed-first: оба reached=true, needsReview=true
 *   изменяются ровно 2 записи
 */
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = process.argv[2];
if (!ROOT) { console.error('usage: node curatedconfirm-order-probe.js <path-to-product-clone>'); process.exit(2); }
const P = path.join(ROOT, 'data', 'atlas');
const read = (f) => JSON.parse(fs.readFileSync(path.join(P, f), 'utf8'));

const review = read('review-decisions.json');
const draft = read('places-draft.json');
const mapping = read('openbible-mapping.json');

const cc = review.curatedConfirm || {};
const exceptions = cc.exceptions || {};
const renames = review.idRenames || {};
const mergeInto = review.mergeInto || {};

// resolveFinalId — воспроизводит scripts/atlas-promote-places.js L87-91
function resolveFinalId(id) {
  const seen = new Set();
  let cur = id;
  while ((mergeInto[cur] || renames[cur]) && !seen.has(cur)) {
    seen.add(cur);
    cur = mergeInto[cur] || renames[cur];
  }
  return cur;
}

function simulate(order) {
  const out = {};
  for (const p0 of draft.places) {
    const p = { ...p0 };
    if (order === 'renamed-first') p.id = resolveFinalId(p.id);
    const singleMap = (p.maps || []).length === 1;
    const isCurated = !!(mapping.overrides && mapping.overrides[p.id]);
    const isException = !!(exceptions && exceptions[p.id]);
    if (isCurated && singleMap && p.geo && !isException) p.needsReview = false;
    if (isException) out[p.id] = { needsReview: p.needsReview, hold: true };
  }
  return out;
}

let failed = false;
const results = {};
for (const mode of ['as-is', 'renamed-first']) {
  results[mode] = simulate(mode);
  console.log(`\n=== ${mode} ===`);
  for (const k of ['salem-moriah', 'mount-sinai']) {
    const hit = k in results[mode];
    console.log(`  ${k}: reached=${hit}${hit ? ` needsReview=${results[mode][k].needsReview}` : ''}`);
  }
}

const a = results['as-is'], b = results['renamed-first'];
const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
const diff = [];
for (const k of keys) {
  const x = a[k] ? a[k].needsReview : '(not reached)';
  const y = b[k] ? b[k].needsReview : '(not reached)';
  if (String(x) !== String(y)) diff.push(`${k}: ${x} -> ${y}`);
}
console.log('\n=== records whose exception handling changes ===');
console.log(diff.length ? diff.join('\n') : '(none)');
console.log(`\nTOTAL CHANGED: ${diff.length}`);

// assertions
const probeOk = ['salem-moriah', 'mount-sinai'].every((k) => !(k in a) && k in b && b[k].needsReview === true);
console.log(`\n${probeOk ? '✅' : '❌'} ordering hypothesis ${probeOk ? 'CONFIRMED' : 'NOT confirmed'} on this tree`);
console.log(`   (expected TOTAL CHANGED = 2 for b7f5ec7; got ${diff.length})`);
process.exit(probeOk ? 0 : 1);
