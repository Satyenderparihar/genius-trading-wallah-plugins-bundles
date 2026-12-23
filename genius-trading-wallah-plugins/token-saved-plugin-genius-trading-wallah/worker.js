// GTW Token Saved & Headroom Compression Studio — AntiGem MCP Worker (v1.0.0)
// Pure sandbox-safe ES module for AntiGem WebView runtime.

const PLUGIN_ID = 'token-saved-plugin-genius-trading-wallah';
const PLUGIN_VERSION = '1.1.0';
const SKILLS = ['headroom-token-saver', 'get-shit-done-workflow'];

async function handleTool(tool, args) {
  switch (tool) {
    case 'gtw_token_saved_status':
      return {
        plugin: PLUGIN_ID,
        version: PLUGIN_VERSION,
        engine: 'headroom (local LLM context & tool-output compression)',
        sources: { headroom: 'headroom/', get_shit_done: 'get-shit-done/' },
        skills: SKILLS,
        status: 'ready'
      };
    default:
      throw new Error(`Unknown tool: ${tool}`);
  }
}

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (!message || message.type !== 'mcp_tool_call') return;
  handleTool(message.tool, message.args || {})
    .then(result => sendResponse(result))
    .catch(err => sendResponse({ isError: true, content: [{ type: 'text', text: err?.message || String(err) }] }));
  return true;
});
