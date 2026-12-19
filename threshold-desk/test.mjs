import {evaluate} from "./model.mjs";
import assert from "node:assert/strict";
assert.deepEqual(evaluate([[.5,true],[.7,false],[.4,true],[.1,false]],.5),
  {hits:1,misses:1,falseAlarms:1,correctRejects:1});
assert.throws(()=>evaluate([[NaN,false]],.5));
