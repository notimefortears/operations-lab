import {search} from "./model.mjs";
import assert from "node:assert/strict";
const data=[{title:"Bürgerbüro",tags:"Straße",online:false}];
assert.equal(search(data,"STRASSE burger",false).length,1);
assert.equal(search(data,"",true).length,0);
assert.equal(search(data,"Berlin",false).length,0);
