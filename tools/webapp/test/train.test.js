// Smoke test for the one browser-free piece of the page logic: buildDecks turns
// the data bundle into the five drill decks. train.js touches localStorage only
// inside renderTrain, so it imports cleanly under node.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const { buildDecks } = await import('../src/train.js');

const blunders = JSON.parse(
  readFileSync(new URL('../../../data/blunders.json', import.meta.url), 'utf8'),
);

const mk = (over) => ({
  url: 'https://example.test/g/1', move_no: 10, color: 'white', played: 'e4',
  best: 'd4', cp_loss: 250, eval_before: 0, think_seconds: 20, phase: 'middlegame',
  fen: 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', motifs: [],
  date: '2026-01-01', ...over,
});

test('buildDecks returns the five decks in order', () => {
  const decks = buildDecks({
    blunders: [], puzzles: [], endgame_drills: [], stats: { winning_blunders_unconverted: 0 },
  });
  assert.deepEqual(decks.map((d) => d.key), ['winning', 'rushed', 'all', 'lichess', 'endgames']);
  for (const d of decks) assert.equal(d.cards.length, 0);
});

test('winning deck needs eval_before >= 200; rushed deck needs think < 5s', () => {
  const data = {
    blunders: [
      mk({ move_no: 1, eval_before: 200, think_seconds: 30 }),
      mk({ move_no: 2, eval_before: 199, think_seconds: 4.9 }),
      mk({ move_no: 3, eval_before: -50, think_seconds: 5 }),
    ],
    puzzles: [{ id: 'abc', fen: 'x', moves: ['e2e4'], rating: 1500, themes: ['fork'], url: 'u' }],
    endgame_drills: [{ id: 'kpk', fen: 'y', label: 'KPK', side: 'white', goal: 'win', hint: 'h' }],
    stats: { winning_blunders_unconverted: 7 },
  };
  const byKey = Object.fromEntries(buildDecks(data).map((d) => [d.key, d]));
  assert.equal(byKey.winning.cards.length, 1);
  assert.equal(byKey.winning.cards[0].moveNo, 1);
  assert.equal(byKey.rushed.cards.length, 1);
  assert.equal(byKey.rushed.cards[0].moveNo, 2);
  assert.equal(byKey.all.cards.length, 3);
  assert.equal(byKey.lichess.cards[0].id, 'lichess:abc');
  assert.equal(byKey.endgames.cards[0].id, 'eg:kpk');
  assert.match(byKey.winning.blurb, /7 of these games/);
});

test('real blunder data builds one card per blunder, each with a solution', () => {
  const decks = buildDecks({
    blunders, puzzles: [], endgame_drills: [], stats: { winning_blunders_unconverted: 0 },
  });
  const all = decks.find((d) => d.key === 'all');
  assert.ok(blunders.length > 0);
  assert.equal(all.cards.length, blunders.length);
  for (const c of all.cards) assert.ok(c.solution[0], `card ${c.id} has no best move`);
});
