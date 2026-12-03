import argparse
import asyncio


#schema-collector-0515 reference implementation
async def main(args):
    return 'implemented schema-collector-0515'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
