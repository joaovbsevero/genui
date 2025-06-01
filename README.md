# GenUI

## Environment variables

Environment variables are expected to be in [`envs/.env`](envs/.env) you can find an example file at [`envs/example.env`](envs/example.env).

## Runnning

Run our backend server with:

```sh
uv sync
python -m genui
```

Use the [inspector](https://github.com/modelcontextprotocol/inspector) to check the MCP server with:

```sh
npx @modelcontextprotocol/inspector node build/index.js
```

Spin up the demo page with:

```sh
cd demo
npm i
npm run dev
```

## Testing

Backend is currently returning a mocked content, modify the file [`genui/apps/gen/controller.py`](genui/apps/gen/controller.py) to send actual requests to OpenAI.

Prompts can be found at [`resources/prompts`](resources/prompts), currently there are two mandatory prompts only.
