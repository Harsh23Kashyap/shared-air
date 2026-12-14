import fs from 'node:fs';
import assert from 'node:assert/strict';
import {solve} from './site/model.mjs';
const data=JSON.parse(fs.readFileSync('results/results.json'));
for(const [known,unknown,optimistic,robust,witness] of data.records){const r=solve(known,unknown);assert.equal(r.optimistic,optimistic);assert.equal(r.robust,robust);assert.equal(r.witness,witness);}
for(const bad of [[-1,0],[1,1],[1024,0],[.5,0]])assert.throws(()=>solve(...bad));
console.log('All59049browser-model projections match frozen results; invalid masks rejected.');
const html=fs.readFileSync('site/index.html','utf8');for(const value of [...Object.values(data.gap_histogram),data.optimistic_unknown_pair_cases,data.scenario_count])assert.ok(html.includes(Number(value).toLocaleString('en-US')),'Missing census value '+value);
