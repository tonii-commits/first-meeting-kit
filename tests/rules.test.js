const test = require("node:test"), assert = require("node:assert");
const { CUSTOMERS, FACTS, WEEK, value, money, say, dealCheck, plan } = require("../rules.js");

test("every customer has a full kit and a public story", () => {
  for (const c of Object.values(CUSTOMERS)) {
    assert.equal(c.ask.length, 3);
    for (const q of c.ask) assert.match(q, /\?$/);
    assert.ok(c.care && c.show && c.line);
    assert.match(c.proof.url, /^https:\/\/www\.tribe\.ai\/case-studies\//);
  }
});
test("the value adds up by hand", () => {
  // 40 people x 6 hours x 48 weeks x $45 = $518,400. 35% of that is $181,440, and half is $90,720.
  const v = value({ people: 40, hours: 6, rate: 45, share: 35 });
  assert.deepEqual([v.now, v.hoped, v.careful, v.hours], [518400, 181440, 90720, 4032]);
});
test("the careful number is never above the hoped-for one", () => {
  for (const c of Object.values(CUSTOMERS)) { const v = value(c.sums); assert.ok(v.careful > 0 && v.careful < v.hoped && v.hoped < v.now); }
});
test("payback uses the careful number, and only when there's a cost", () => {
  assert.equal(value({ people: 10, hours: 10, rate: 50, share: 50, cost: 60000 }).months, 12);
  assert.equal(value({ people: 10, hours: 10, rate: 50, share: 50 }).months, null);
  assert.equal(value({ people: 0, hours: 10, rate: 50, share: 50, cost: 60000 }).months, null);
});
test("empty or silly numbers never break the page", () => {
  const v = value({ people: "", hours: -4, rate: "abc", share: 900 });
  assert.equal(v.now, 0);
  assert.match(say(v), /together/);
  assert.ok(value({ people: 10, hours: 10, rate: 10, share: 500 }).hoped < value({ people: 10, hours: 10, rate: 10, share: 90 }).now);
  assert.match(say(value({ people: 10, hours: 10, rate: 10, share: 0 })), /find out/);
});
test("money is easy to say", () => { assert.deepEqual([money(950), money(90720), money(1140000)], ["$950", "$91K", "$1.14M"]); });
test("the eight facts spell MEDDPICC", () => { assert.equal(FACTS.map((f) => f.letter).sort().join(""), [..."MEDDPICC"].sort().join("")); });
test("a deal stays out of the forecast until the problem and the number are known", () => {
  assert.match(dealCheck([]).stage, /out/);
  assert.match(dealCheck(FACTS.map((f) => f.id).filter((i) => i !== "metrics")).stage, /out/);
  assert.match(dealCheck(["pain", "metrics", "champion"]).stage, /early/);
  assert.match(dealCheck(["pain", "metrics", "champion", "buyer"]).stage, /maybe/);
  assert.equal(dealCheck(FACTS.map((f) => f.id)).stage, "Forecast it");
});
test("the next question is always about something still missing", () => {
  assert.equal(dealCheck(["pain"]).ask, FACTS[1].ask);
  assert.equal(dealCheck(["metrics"]).ask, FACTS[0].ask);
});
test("the first week has a clear finish line each day", () => { assert.equal(WEEK.length, 5); assert.ok(WEEK.every((d) => d.do && d.done)); });
test("the copied plan carries the whole kit", () => {
  for (const [id, c] of Object.entries(CUSTOMERS)) { const t = plan(id, value(c.sums)); for (const x of [c.line, c.show, c.proof.url, ...c.ask]) assert.ok(t.includes(x)); }
});
