# mcp-math

A stdio MCP server that gives agents access to basic arithmetic and scientific functions.

## Setup

Install Python 3.10 or newer, then install the dependency:

```sh
python -m pip install -r requirements.txt
```

Start the server with `python server.py`, or configure an MCP client to launch it:

```json
{
  "mcpServers": {
    "math": {
      "command": "python",
      "args": ["/absolute/path/to/mcp-math/server.py"]
    }
  }
}
```

## Tools

- `arithmetic`: `add`, `subtract`, `multiply`, `divide`, and `power`, with operands `a` and `b` (base and exponent for `power`).
- `scientific`: `sqrt`, `abs`, `exp`, `log` (natural logarithm), `log10`, `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `floor`, `ceil`, and `round`, with a `value` argument. Trigonometric angles are in radians.

Operations without a finite real result, including division by zero, return a tool error. Run the tests with `python -m unittest discover -s test`.
