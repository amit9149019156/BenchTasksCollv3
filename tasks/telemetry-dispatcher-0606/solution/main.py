import argparse
import asyncio


#telemetry-dispatcher-0606 reference implementation
async def main(args):
    return 'implemented telemetry-dispatcher-0606'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--agent_workspace', required=False)
    args = parser.parse_args()
    print(asyncio.run(main(args)))
