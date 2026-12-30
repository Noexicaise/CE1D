import assert from "node:assert/strict";
function totalMaximum(rows){const groups=new Map();let total=0;for(const r of rows){if(r.exclusiveGroup)groups.set(r.exclusiveGroup,Math.max(groups.get(r.exclusiveGroup)||0,r.points));else total+=r.points;}for(const n of groups.values())total+=n;return total;}
function totalAwarded(rows){const groups=new Map();let total=0;for(const r of rows){if(r.exclusiveGroup)groups.set(r.exclusiveGroup,Math.max(groups.get(r.exclusiveGroup)||0,r.awarded));else total+=r.awarded;}for(const n of groups.values())total+=n;return total;}
assert.equal(totalMaximum([{points:2},{points:3,exclusiveGroup:"level"},{points:5,exclusiveGroup:"level"},{points:1}]),8);
assert.equal(totalAwarded([{awarded:1},{awarded:2,exclusiveGroup:"level"},{awarded:4,exclusiveGroup:"level"},{awarded:1}]),6);
assert.equal(totalMaximum([{points:2},{points:3}]),5);
assert.equal(totalAwarded([{awarded:1},{awarded:2}]),3);
console.log("4 tests rubric groups: OK");
