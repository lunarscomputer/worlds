const koreanUnicodeRanges = require('./unicodes/korean');
const japaneseUnicodeRanges = require('./unicodes/japanese');
const chinesetcUnicodeRanges = require('./unicodes/chinesetc');
const chinesescUnicodeRanges = require('./unicodes/chinesesc');
const condensedUnicodeRanges = require('./unicodes/condensed');
const serifUnicodeRanges = require('./unicodes/serif');

const families = [
  {
    type: 'Mono',
    name: 'Worldly Mono',
    packageName: 'worldly-mono',
    hasItalic: true,
    unicodes: ['Latin1', 'Latin2', 'Latin3', 'Pi', 'Cyrillic'],
  },
  {
    type: 'Sans',
    name: 'Worldly Neue',
    packageName: 'worldly-neue',
    hasItalic: true,
    unicodes: ['Latin1', 'Latin2', 'Latin3', 'Pi', 'Cyrillic', 'Greek'],
  },
  {
    type: 'Sans Cond',
    preferredName: 'Sans Condensed',
    hasItalic: true,
    name: 'Worldly Neue Condensed',
    packageName: 'worldly-neue-condensed',
    unicodes: condensedUnicodeRanges.map(({ type }) => type)
  },
  {
    type: 'Sans Hebrew',
    name: 'Worldly Hebrew',
    packageName: 'worldly-hebrew',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Devanagari',
    name: 'Worldly Devanagari',
    packageName: 'worldly-devanagari',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Thai',
    name: 'Worldly Thai',
    packageName: 'worldly-thai',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans Thai Looped',
    name: 'Worldly Thai Looped',
    packageName: 'worldly-thai-looped',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Serif',
    name: 'Worldly Roman',
    packageName: 'worldly-roman',
    hasItalic: true,
    unicodes: serifUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans Arabic',
    name: 'Worldly Arabic',
    packageName: 'worldly-arabic',
    hasItalic: false,
    unicodes: [],
  },
  {
    type: 'Sans KR',
    name: 'Worldly Korean',
    packageName: 'worldly-korean',
    hinted: true,
    hasItalic: false,
    unicodes: koreanUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans JP',
    name: 'Worldly Japanese',
    packageName: 'worldly-japanese',
    hinted: true,
    hasItalic: false,
    unicodes: japaneseUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans TC',
    name: 'Worldly Traditional Chinese',
    packageName: 'worldly-traditional-chinese',
    hinted: true,
    hasItalic: false,
    unicodes: chinesetcUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Sans SC',
    name: 'Worldly Simplified Chinese',
    packageName: 'worldly-simplified-chinese',
    hinted: true,
    hasItalic: false,
    unicodes: chinesescUnicodeRanges.map(({ type }) => type),
  },
  {
    type: 'Math',
    name: 'Worldly Math',
    packageName: 'worldly-math',
    hasItalic: false,
    unicodes: [],
    weights: ['Regular'],
  },
];

module.exports = families;
