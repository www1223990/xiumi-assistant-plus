import test from 'node:test'
import assert from 'node:assert/strict'
import { buildThemedHtml, resolveTheme } from '../theme.js'

test('buildThemedHtml applies per-paragraph alignment objects', () => {
  const theme = resolveTheme('minimal', 'vermilion', { title: '测试', textPreview: '测试' })
  const html = buildThemedHtml({
    title: '测试',
    paragraphs: [
      { text: '左对齐段落', align: 'left' },
      { text: '居中段落', align: 'center' },
      { text: '右对齐段落', align: 'right' },
      { text: '两端对齐段落', align: 'justify' },
    ],
    theme,
    includeTitle: false,
  })
  assert.match(html, /text-align:left;[\s\S]*左对齐段落/)
  assert.match(html, /text-align:center;[\s\S]*居中段落/)
  assert.match(html, /text-align:right;[\s\S]*右对齐段落/)
  assert.match(html, /text-align:justify;[\s\S]*两端对齐段落/)
})

test('buildThemedHtml keeps plain string paragraphs working', () => {
  const theme = resolveTheme('minimal', 'vermilion', { title: '测试', textPreview: '测试' })
  const html = buildThemedHtml({
    title: '测试',
    paragraphs: ['普通段落'],
    theme,
    includeTitle: false,
  })
  assert.match(html, /普通段落/)
  assert.doesNotMatch(html, /undefined/)
})
