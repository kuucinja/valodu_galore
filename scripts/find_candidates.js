// Finds every word in a frequency list that contains a given root, excluding
// words already present in the trainer's DATA array. Processes one root at a
// time with no shared/competing limit, so a prolific root (e.g. dzīv-) can
// never crowd out a thin root (e.g. zem-) the way a single batched grep can.
//
// Usage:
//   node scripts/find_candidates.js ru          -> scans every root already in russian_root_trainer.html
//   node scripts/find_candidates.js lv          -> scans every root already in latvian_root_trainer.html
//   node scripts/find_candidates.js ru серд- вод-   -> scans only the given roots

const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');

const CONFIG = {
  ru: {
    freqFile: path.join(ROOT, 'data/russian_100k_frequency.txt'),
    trainerFile: path.join(ROOT, 'russian_root_trainer.html'),
    outFile: path.join(ROOT, 'data/russian_candidates.md'),
    wordKey: 'ru',
    loadFreq: (raw) => raw.split('\n').map((w, i) => ({ word: w.trim(), rank: i + 1 })).filter(e => e.word),
  },
  lv: {
    freqFile: path.join(ROOT, 'data/latvian_25k_frequency.tsv'),
    trainerFile: path.join(ROOT, 'latvian_root_trainer.html'),
    outFile: path.join(ROOT, 'data/latvian_candidates.md'),
    wordKey: 'word',
    loadFreq: (raw) => raw.split('\n').slice(1).map((line, i) => {
      const [lemma, pos] = line.split('\t');
      return lemma ? { word: lemma.trim(), pos, rank: i + 1 } : null;
    }).filter(Boolean),
  },
};

function extractData(file) {
  const html = fs.readFileSync(file, 'utf8');
  const m = html.match(/const DATA = (\[[\s\S]*?\n\]);/);
  return eval(m[1]);
}

function bareRoots(rootLabel) {
  // "draug-/draudz-" -> ["draug", "draudz"], "серд-" -> ["серд"]
  return rootLabel.split('/').map(r => r.trim().replace(/-/g, '').toLowerCase());
}

const lang = process.argv[2];
if (!CONFIG[lang]) {
  console.error('Usage: node find_candidates.js <ru|lv> [root1 root2 ...]');
  process.exit(1);
}
const cfg = CONFIG[lang];

const DATA = extractData(cfg.trainerFile);
const existing = new Set();
DATA.forEach(fam => fam.words.forEach(w => existing.add(w[cfg.wordKey].toLowerCase())));

const roots = process.argv.length > 3
  ? process.argv.slice(3)
  : DATA.map(f => f.root);

const freq = cfg.loadFreq(fs.readFileSync(cfg.freqFile, 'utf8'));

let out = `# Candidates for ${lang} (generated ${new Date().toISOString()})\n\n`;
out += `Existing words already in trainer: ${existing.size}. Frequency list size: ${freq.length}.\n\n`;

for (const rootLabel of roots) {
  const variants = bareRoots(rootLabel);
  const matches = freq.filter(e => {
    const w = e.word.toLowerCase();
    return variants.some(v => w.includes(v)) && !existing.has(w);
  });
  out += `## ${rootLabel}  (${matches.length} new candidates)\n\n`;
  if (matches.length === 0) {
    out += '_none found_\n\n';
    continue;
  }
  for (const m of matches) {
    out += `- ${m.word}${m.pos ? '  `' + m.pos + '`' : ''}  (rank ${m.rank})\n`;
  }
  out += '\n';
}

fs.writeFileSync(cfg.outFile, out);
console.log(`Wrote ${cfg.outFile}`);
console.log(`Roots scanned: ${roots.length}`);
