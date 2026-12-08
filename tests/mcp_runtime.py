"""Real SDK stdio handshake, tools, permissions, and snapshot revocation."""
import asyncio,json,os,sys,tempfile
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[1]
async def main():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'synthetic.json'
        record=dict(id='demo',title='Example',category='Example',provider='Original',locator='1',rights='permitted',basis='Original work I own',permissionRef='synthetic',confirmed=True,enabled=True,demoApproved=True,text='Synthetic voltage lesson')
        def write(enabled):p.write_text(json.dumps(dict(schema='student-hub-sources/2',sources=[dict(record,enabled=enabled)])))
        write(True)
        params=StdioServerParameters(command=sys.executable,args=[str(ROOT/'mcp'/'server.py')],env={**os.environ,'STUDENT_HUB_SOURCES':str(p)})
        async with stdio_client(params) as (r,w):
            async with ClientSession(r,w) as session:
                await session.initialize()
                tools=await session.list_tools()
                assert len(tools.tools)==7
                hit=await session.call_tool('read_section',{'source_id':'demo'})
                assert not hit.isError and 'Synthetic voltage lesson' in str(hit.content)
                missing=await session.call_tool('read_section',{'source_id':'missing'})
                assert missing.isError
                bad=await session.call_tool('read_section',{'source_id':'demo','length':2001})
                assert bad.isError
                write(False)
                revoked=await session.call_tool('read_section',{'source_id':'demo'})
                assert revoked.isError
                print('PASS: SDK handshake, seven tools, permitted read, missing ID, bounds, revocation by snapshot replacement')
if __name__=='__main__':asyncio.run(main())
