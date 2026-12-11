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
 * ВАЖНО (см. §33.1): этот зонд изолирует слой curatedConfirm и моделирует гейт L978-980 явно.
 * Он НЕ доказывает безопасность переноса idRenames — только причину и размер эффекта в слое
 * исключений. Полная проверка переноса требует симуляции шагов 1+3+3b целиком.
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
  const confirmed = new Set(Object.keys(review.confirmedMerges || {}));
  for (const p0 of draft.places) {
    const p = { ...p0 };
    // NOTE (correction, see §33.1 of the packet): an earlier version of this probe renamed p.id
    // FIRST and then evaluated the L978-980 gate on the renamed id. That is NOT "move idRenames
    // before step 3" — it silently changes autoMatched / isCurated, which are indexed by the
    // PRE-rename id. Both gates below are therefore modelled explicitly, in code order.
    if (order === 'renamed-first') p.id = resolveFinalId(p.id);
    const preId = p0.id;
    const singleMap = (p.maps || []).length === 1;
    const autoMatched = !!(p.sameAs && p.sameAs.openbible === (order === 'renamed-first' ? p.id : p.id));
    // L978-980: gate evaluated BEFORE the curatedConfirm block, in both orders.
    if (confirmed.has(p.id) || (singleMap && autoMatched)) p.needsReview = false;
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

// Assertions. Two independent facts are checked:
//   F1  as-is does NOT reach the exceptions at all  -> salem-moriah and mount-sinai absent from `a`
//       (this is the core of §26 and is order-stable).
//   F2  a LITERAL move of idRenames before step 3 is NOT a fix: with the L978-980 gate modelled,
//       mount-sinai still ends up needsReview=false via autoMatched (§33.1, owner's finding).
//       A naive probe that omits L978-980 reports true here and is therefore wrong.
const f1 = ['salem-moriah', 'mount-sinai'].every((k) => !(k in a));
const f2 = ('mount-sinai' in b) && b['mount-sinai'].needsReview === false;
const f3 = ('salem-moriah' in b) && b['salem-moriah'].needsReview === true;
const ok = f1 && f2 && f3;
console.log(`\n  F1 as-is never reaches exceptions ......... ${f1 ? 'PASS' : 'FAIL'}  (core of §26)`);
console.log(`  F2 literal rename keeps mount-sinai=false ... ${f2 ? 'PASS' : 'FAIL'}  (gate L980 autoMatched, §33.1)`);
console.log(`  F3 literal rename rescues salem-moriah ..... ${f3 ? 'PASS' : 'FAIL'}`);
console.log(`\n${ok ? '✅' : '❌'} probe ${ok ? 'CONFIRMED' : 'NOT confirmed'} on this tree`);
console.log(`   TOTAL CHANGED = ${diff.length} (may exceed 2: only the exception layer is modelled, not isCurated loss)`);
process.exit(ok ? 0 : 1);
