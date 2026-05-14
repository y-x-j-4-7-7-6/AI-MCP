from mcp.server.fastmcp import FastMCP
import tools

mcp = FastMCP('host info mcp')
mcp.add_tool(tools.get_host_info)

@mcp.tool()
def foo():
  pass

def main():
  mcp.run()

if __name__ == '__main__':
  main()