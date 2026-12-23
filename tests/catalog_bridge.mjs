// node --test tests/catalog_bridge.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";

test("MCP Apps distinguishes the initialization request from subsequent notifications", () => {
  const file = new URL("../wallet/catalogo.html", import.meta.url);
  const script = readFileSync(file, "utf8").split("<script>")[1].split("</script>")[0];
  const sent = [];
  const parent = { postMessage: message => sent.push(structuredClone(message)) };
  const listeners = {};
  runInNewContext(script, {
    __SOURCES__: {},
    window: { parent, addEventListener: (name, fn) => { listeners[name] = fn; } },
    document: { addEventListener() {}, querySelector() {} },
    ResizeObserver: class { observe() {} },
  });
  assert.equal(sent.length, 1);
  assert.equal(sent[0].method, "ui/initialize");
  assert.equal(sent[0].jsonrpc, "2.0");
  assert.ok(Number.isInteger(sent[0].id));
  const data = { jsonrpc: "2.0", id: sent[0].id, result: {} };
  listeners.message({source: {}, data});
  assert.equal(sent.length, 1);
  listeners.message({source: parent, data});
  assert.deepEqual(sent[1], {jsonrpc:"2.0", method:"ui/notifications/initialized"});
});
