import asyncio
from viam.module.module import Module
from models.arm import Arm as ArmModel


if __name__ == '__main__':
    asyncio.run(Module.run_from_registry())
