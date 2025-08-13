from mcp.server.fastmcp import FastMCP
mcp=FastMCP("Math")
@mcp.tool()
def add(a:int,b:int)->int:
    """add these two number"""
    return a+b
def mul(a:int,b:int)->int:
    """multiple these two number"""
    return a*b
if __name__=="__main__":
    mcp.run(transport="stdio")    