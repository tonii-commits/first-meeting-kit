// Everything the kit knows and works out. No page code in here, so every rule can be tested.
const TRIBE = "https://www.tribe.ai/case-studies";

const CUSTOMERS = {
  health: {
    chip: "Health company", tag: "Health",
    care: "Getting people to the right care faster, without putting private data at risk.",
    ask: ["Where do patients or members get stuck today?", "How many staff hours go into fixing that each week?", "Who has to approve anything that touches patient data?"],
    show: "Type a health worry in plain words. Show how it turns into a short list of the right doctors.",
    line: "Tell me about the last person who gave up before they found the right doctor.",
    proof: { who: "Kyruus Health", did: "Members describe what's wrong in their own words, and Guide helps them find the right provider.", fact: "Six months of expected work was finished in two.", url: TRIBE + "/kyruus-health" },
    sums: { people: 40, hours: 6, rate: 45, share: 35 },
  },
  advice: {
    chip: "Consulting firm", tag: "Consulting",
    care: "Giving clients an answer sooner, with every claim backed by a source.",
    ask: ["What does your team still look up by hand?", "How long does a first draft take today?", "How do you check a number before a client sees it?"],
    show: "Start with a pile of public documents. End with a one-page summary where every line links to its source.",
    line: "Which part of the last project took days and shouldn't have?",
    proof: { who: "A global consulting firm", did: "Tribe built a research assistant for the firm's early look at companies.", fact: "Research went from 7 to 10 days to under 1 day.", url: TRIBE + "/expediting-outside-in-due-diligence-with-ai-insights" },
    sums: { people: 25, hours: 10, rate: 95, share: 40 },
  },
  software: {
    chip: "Software company", tag: "Software",
    care: "Fixing problems before customers notice, and shipping AI features people really use.",
    ask: ["What happens in the first ten minutes after something breaks?", "How many people get pulled in?", "What have you already tried with AI, and where did it stop?"],
    show: "Paste in a messy error log. Show the likely cause and the next step in plain words.",
    line: "Walk me through the last time something broke at two in the morning.",
    proof: { who: "Sumo Logic", did: "Tribe helped build a tool that reads messy logs and points to the likely cause.", fact: "Finding the cause went from hours or days to under a minute.", url: TRIBE + "/sumo-logic" },
    sums: { people: 30, hours: 5, rate: 90, share: 40 },
  },
  food: {
    chip: "Food business", tag: "Food",
    care: "Less typing and paperwork, so the team can get back to the kitchen.",
    ask: ["What do people still type in by hand?", "Where do mistakes show up, and what do they cost?", "Which system has to stay exactly as it is?"],
    show: "Drop in a messy recipe file. Show it come out clean, with every ingredient in the right place.",
    line: "What's the most boring job in the building that still has to be done right?",
    proof: { who: "Galley", did: "Tribe built a tool that turns recipe files into clean data.", fact: "Adding a recipe went from up to 10 minutes to under one.", url: TRIBE + "/galley" },
    sums: { people: 20, hours: 8, rate: 32, share: 50 },
  },
};

const WEEKS = 48; // working weeks in a year

const clamp = (n, lo, hi) => Math.min(hi, Math.max(lo, Number.isFinite(Number(n)) ? Number(n) : lo));

// A yearly value a seller can say out loud. The careful number is half the hoped-for one.
function value({ people, hours, rate, share, cost = 0 }) {
  const p = Math.floor(clamp(people, 0, 100000)), h = clamp(hours, 0, 80), r = clamp(rate, 0, 1000), s = clamp(share, 0, 90) / 100, c = clamp(cost, 0, 1e9);
  const now = p * h * WEEKS * r, hoped = Math.round(now * s), careful = Math.round(hoped / 2);
  const months = c > 0 && careful > 0 ? Math.ceil((c / careful) * 12 * 10) / 10 : null;
  return { now: Math.round(now), hours: Math.round(p * h * WEEKS * s), hoped, careful, months };
}

const money = (n) => n >= 1e6 ? `$${(Math.round(n / 1e4) / 100).toString()}M` : n >= 1e3 ? `$${Math.round(n / 1e3)}K` : `$${Math.round(n)}`;

function say(v) {
  if (!v.now) return "Fill in the numbers together, in the meeting. They'll trust a number they helped make.";
  if (!v.careful) return `This costs you about ${money(v.now)} a year today. Let's find out how much of it AI could take on.`;
  return `This costs you about ${money(v.now)} a year today. A careful guess is that we could save ${money(v.careful)} of it. Which of these numbers looks wrong to you?`;
}

// MEDDPICC, in plain words and in the order I'd fill it in.
const FACTS = [
  { id: "pain", letter: "I", name: "The problem", formal: "Identified pain", know: "What hurts today", ask: "What happens if nothing changes this year?" },
  { id: "metrics", letter: "M", name: "The number", formal: "Metrics", know: "What result would prove it worked", ask: "What number would make this an easy yes?" },
  { id: "champion", letter: "C", name: "The helper", formal: "Champion", know: "Who wants this when you're not in the room", ask: "Who on your team would be happiest if this worked?" },
  { id: "buyer", letter: "E", name: "The budget owner", formal: "Economic buyer", know: "Who can say yes to the money", ask: "Who signs off on something this size, and can we meet them?" },
  { id: "criteria", letter: "D", name: "The checklist", formal: "Decision criteria", know: "How they'll compare choices", ask: "What would you need to see before picking anyone?" },
  { id: "process", letter: "D", name: "The steps", formal: "Decision process", know: "What happens between yes and a start date", ask: "What did the last project like this go through to get approved?" },
  { id: "paper", letter: "P", name: "The paperwork", formal: "Paper process", know: "Legal, security and buying rules", ask: "How long do legal and security usually take?" },
  { id: "rivals", letter: "C", name: "The other choices", formal: "Competition", know: "Who else they're talking to, or if they may do nothing", ask: "What else are you looking at, including building it yourselves?" },
];

// What to do next and whether the deal belongs in the forecast.
function dealCheck(known) {
  const has = new Set(known), missing = FACTS.filter((f) => !has.has(f.id)), miss = (...ids) => ids.some((i) => !has.has(i));
  const [stage, next] = miss("pain", "metrics") ? ["Keep it out of the forecast", "Go back and learn what the problem costs them."]
    : miss("champion", "buyer") ? ["Too early to forecast", "Find the person who can say yes, and the one who'll push for it."]
    : miss("criteria", "process", "paper", "rivals") ? ["Forecast it as a maybe", "Write the steps to a start date together, and fill in what's missing."]
    : ["Forecast it", "Agree on a start date and share the plan in writing."];
  return { count: FACTS.length - missing.length, missing, stage, next, ask: missing[0] ? missing[0].ask : "What could still slow this down?" };
}

const WEEK = [
  { day: "Monday", do: "Read two customer stories", done: "You can tell one in a minute, with no slides." },
  { day: "Tuesday", do: "Sit in on two real calls", done: "You wrote down three questions you'd steal." },
  { day: "Wednesday", do: "Pack a kit for one real customer", done: "An engineer checked what you plan to show." },
  { day: "Thursday", do: "Practice the meeting twice", done: "Your buddy says yes to meeting you again." },
  { day: "Friday", do: "Join a first meeting", done: "Your notes answer at least three of the eight questions." },
];

// The plan a seller can copy out of the kit.
function plan(id, v) {
  const c = CUSTOMERS[id];
  return [`First meeting: ${c.chip.toLowerCase()}`, "", `They probably care about: ${c.care}`, "", "Open with", c.line, "", "Ask", ...c.ask.map((q) => `- ${q}`), "", "Show", c.show, "", "Value", say(v), "", "Customer story", `${c.proof.who}. ${c.proof.fact}`, c.proof.url, "", "Before you leave", "Agree on one problem, one person and one date."].join("\n");
}

if (typeof module !== "undefined") module.exports = { CUSTOMERS, FACTS, WEEK, WEEKS, value, money, say, dealCheck, plan };
