'use strict';
/* Offline DOM interaction smoke check. Does not claim browser visual QA. */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const file = path.join(__dirname, '../docs/testing/models/2026-11-29-employment-rebuild/kehillah-employment-rebuild.html');
const html = fs.readFileSync(file, 'utf8');
assert(!/<!doctype|<html|<head>|<body>/i.test(html));
assert(!html.includes('__MODEL_'));
assert(Buffer.byteLength(html) < 1_000_000);
const nodes = new Map();
class Element {
  constructor(id) { this.events = {}; this.children = []; this.textContent = ''; this.value = ''; if (id) this.id = id; }
  set id(value) { this._id = value; nodes.set(value, this); }
  get id() { return this._id; }
  querySelector(selector) { const e = nodes.get(selector.slice(1)); assert(e, `Missing element ${selector}`); return e; }
  append(child) { this.children.push(child); }
  addEventListener(name, fn) { this.events[name] = fn; }
}
for (const match of html.matchAll(/\bid="([^"]+)"/g)) { assert(!nodes.has(match[1]), 'Duplicate ID'); new Element(match[1]); }
const dataMatch = html.match(/<script type="application\/json" id="keh-model-data">([\s\S]*?)<\/script>/);
assert.deepEqual(JSON.parse(dataMatch[1]), JSON.parse(fs.readFileSync(path.join(path.dirname(file), 'kehillah_employment_model.json'), 'utf8')));
assert(html.includes(fs.readFileSync(path.join(__dirname, 'kehillah_employment_prototype.js'), 'utf8').trim()));
nodes.get('keh-model-data').textContent = dataMatch[1];
const saved = [];
const context = {
  document: { getElementById: id => nodes.get(id), createElement: () => new Element(), createTextNode: text => ({ textContent: text }) },
  openai: { widgetState: null, setWidgetState: state => { saved.push(state); return Promise.resolve(); } },
  addEventListener: () => {},
};
context.window = context;
vm.createContext(context);
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)]
  .filter(match => !match[0].startsWith('<script type="application/json"'));
for (const script of scripts) vm.runInContext(script[1], context);
const initialAffluence = Number(nodes.get('keh-affluence').textContent);
const initialGreatness = Number(nodes.get('keh-learning').textContent.split(' ')[1]);
nodes.get('keh-mix').value = 'scholarly';
nodes.get('keh-mix').events.change();
assert(Number(nodes.get('keh-affluence').textContent) < initialAffluence);
assert(Number(nodes.get('keh-learning').textContent.split(' ')[1]) > initialGreatness);
nodes.get('keh-adults').value = '25';
nodes.get('keh-adults').events.input();
assert.equal(nodes.get('keh-without').textContent, 5);
nodes.get('keh-adults').value = '1';
nodes.get('keh-adults').events.input();
assert.equal(nodes.get('keh-error').hidden, false);
assert.equal(nodes.get('keh-affluence').textContent, '—');
assert(saved.length >= 3);
assert(JSON.stringify(saved.at(-1)).length < 16384);
console.log('PASS offline preview: profile change, population change, invalid-state feedback, saved state and element wiring. Browser rendering not inspected.');
