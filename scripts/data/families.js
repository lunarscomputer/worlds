const koreanUnicodeRanges = require('./unicodes/korean');
const japaneseUnicodeRanges = require('./unicodes/japanese');
const chinesetcUnicodeRanges = require('./unicodes/chinesetc');
const chinesescUnicodeRanges = require('./unicodes/chinesesc');
const serifUnicodeRanges = require('./unicodes/serif');
const monoUnicodeRanges = require('./unicodes/mono');

const families = [
  {
    type: 'Sans Variable',
    name: 'Worldly Neue Variable',
    packageName: 'worldly-neue-variable',
    fontPrefix: 'WorldlyNeue',
    hasItalic: true,
    variable: true,
    unicodes: ['Latin1', 'Latin2', 'Latin3', 'Pi'],
  },
  {
    type: 'Mono',
    name: 'Worldly Mono',
    packageName: 'worldly-mono',
    fontPrefix: 'WorldlyMono',
    hasItalic: true,
    unicodes: monoUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans Hebrew',
    name: 'Worldly Hebrew',
    packageName: 'worldly-hebrew',
    fontPrefix: 'WorldlyHebrew',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Devanagari',
    name: 'Worldly Devanagari',
    packageName: 'worldly-devanagari',
    fontPrefix: 'WorldlyDevanagari',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Thai',
    name: 'Worldly Thai',
    packageName: 'worldly-thai',
    fontPrefix: 'WorldlyThai',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Thai Looped',
    name: 'Worldly Thai Looped',
    packageName: 'worldly-thai-looped',
    fontPrefix: 'WorldlyThaiLooped',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Serif',
    name: 'Worldly Roman',
    packageName: 'worldly-roman',
    fontPrefix: 'WorldlyRoman',
    hasItalic: true,
    unicodes: serifUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans Arabic',
    name: 'Worldly Arabic',
    packageName: 'worldly-arabic',
    fontPrefix: 'WorldlyArabic',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans KR',
    name: 'Worldly Korean',
    packageName: 'worldly-korean',
    fontPrefix: 'WorldlyKorean',
    hinted: true,
    hasItalic: false,
    unicodes: koreanUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans JP',
    name: 'Worldly Japanese',
    packageName: 'worldly-japanese',
    fontPrefix: 'WorldlyJapanese',
    hinted: true,
    hasItalic: false,
    unicodes: japaneseUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans TC',
    name: 'Worldly Traditional Chinese',
    packageName: 'worldly-traditional-chinese',
    fontPrefix: 'WorldlyTraditionalChinese',
    hinted: true,
    hasItalic: false,
    unicodes: chinesetcUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans SC',
    name: 'Worldly Simplified Chinese',
    packageName: 'worldly-simplified-chinese',
    fontPrefix: 'WorldlySimplifiedChinese',
    hinted: true,
    hasItalic: false,
    unicodes: chinesescUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Math',
    name: 'Worldly Math',
    packageName: 'worldly-math',
    fontPrefix: 'WorldlyMath',
    hasItalic: false,
    unicodes: [],
    weights: ['Regular'],
  },
];

module.exports = families;
