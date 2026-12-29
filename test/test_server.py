import asyncio
import sys
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER = Path(__file__).resolve().parents[1] / "server.py"


class MathServerTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.transport_context = stdio_client(
            StdioServerParameters(command=sys.executable, args=[str(SERVER)])
        )
        self.read, self.write = await self.transport_context.__aenter__()
        self.session_context = ClientSession(self.read, self.write)
        self.session = await self.session_context.__aenter__()
        await self.session.initialize()

    async def asyncTearDown(self):
        await self.session_context.__aexit__(None, None, None)
        await self.transport_context.__aexit__(None, None, None)

    async def call(self, name, arguments):
        return await self.session.call_tool(name, arguments)

    async def test_tools_and_valid_operations(self):
        response = await self.session.list_tools()
        self.assertEqual(
            sorted(tool.name for tool in response.tools), ["arithmetic", "scientific"]
        )

        for operation, a, b, expected in [
            ("add", 2, 3, "5"),
            ("subtract", 2, 3, "-1"),
            ("multiply", 2, 3, "6"),
            ("divide", 6, 3, "2"),
            ("power", 2, 3, "8"),
        ]:
            result = await self.call("arithmetic", {"operation": operation, "a": a, "b": b})
            self.assertEqual(result.content[0].text, expected)

        for operation, value, expected in [
            ("sqrt", 9, "3"),
            ("log", 1, "0"),
            ("sin", 0, "0"),
            ("cos", 0, "1"),
        ]:
            result = await self.call("scientific", {"operation": operation, "value": value})
            self.assertEqual(result.content[0].text, expected)

    async def test_invalid_operations_and_non_finite_results_are_errors(self):
        for name, arguments in [
            ("arithmetic", {"operation": "divide", "a": 1, "b": 0}),
            ("arithmetic", {"operation": "multiply", "a": 1e308, "b": 1e308}),
            ("scientific", {"operation": "sqrt", "value": -1}),
            ("scientific", {"operation": "log", "value": 0}),
            ("scientific", {"operation": "unknown", "value": 1}),
            ("arithmetic", {"operation": "add", "a": 1}),
        ]:
            result = await self.call(name, arguments)
            self.assertTrue(result.isError)


if __name__ == "__main__":
    unittest.main()
