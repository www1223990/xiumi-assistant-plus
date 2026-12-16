import test from 'node:test'
import assert from 'node:assert/strict'
import { AESTHETIC_GUIDANCE } from '../index.js'

test('aesthetic guidance keeps the rich, varied component preference', () => {
  assert.equal(AESTHETIC_GUIDANCE.preference, 'rich-varied')
  assert.ok(AESTHETIC_GUIDANCE.summary.includes('多种'))
  assert.ok(AESTHETIC_GUIDANCE.componentRecipe.length >= 4)
  const joined = AESTHETIC_GUIDANCE.componentRecipe.join('\n')
  assert.match(joined, /afterText/)
  assert.match(joined, /slots/)
  assert.match(joined, /preview=true/)
  assert.match(joined, /imageSlots/)
  assert.match(joined, /paragraphs/)
})
